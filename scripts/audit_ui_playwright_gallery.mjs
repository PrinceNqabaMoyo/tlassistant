import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { chromium } from 'playwright';

const ROOT = process.cwd();
const PAYLOADS_PATH = path.join(ROOT, 'reports', 'data', 'pedagogical_stage_c_payloads.json');
const OUT_JSON = path.join(ROOT, 'reports', 'data', 'pedagogical_stage_c_report.json');
const OUT_HTML = path.join(ROOT, 'reports', 'pedagogical_visual_gallery.html');
const HARNESS_URL = 'http://127.0.0.1:5173/?harness=universal_workspace';

async function isServerUp(url) {
  try {
    const res = await fetch(url);
    return res.ok;
  } catch {
    return false;
  }
}

async function ensureDevServer() {
  if (await isServerUp(HARNESS_URL)) {
    return { startedByUs: false, proc: null };
  }
  const proc = spawn('npx.cmd', ['vite', 'preview', '--port', '5173', '--host', '127.0.0.1'], {
    cwd: ROOT,
    shell: true,
    stdio: 'ignore',
  });
  for (let i = 0; i < 60; i++) {
    await new Promise((r) => setTimeout(r, 500));
    if (await isServerUp(HARNESS_URL)) {
      return { startedByUs: true, proc };
    }
  }
  proc.kill();
  throw new Error('Vite preview server did not start on 127.0.0.1:5173 within 30s');
}

(async () => {
  if (!fs.existsSync(PAYLOADS_PATH)) {
    throw new Error(`Missing payloads file: ${PAYLOADS_PATH}. Run python scripts/build_stage_c_payloads.py first.`);
  }
  const { items } = JSON.parse(fs.readFileSync(PAYLOADS_PATH, 'utf-8'));
  const { startedByUs, proc } = await ensureDevServer();

  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu'],
  });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await context.newPage();

  const consoleErrors = [];
  const pageErrors = [];
  page.on('console', (msg) => {
    if (msg.type() === 'error') consoleErrors.push(msg.text());
  });
  page.on('pageerror', (err) => pageErrors.push(err.message));

  await page.goto(HARNESS_URL, { waitUntil: 'commit', timeout: 90000 });
  await page.waitForSelector('[data-testid="universal-workspace-harness-ready"]', { timeout: 90000 });

  const results = [];
  const failures = [];

  for (let i = 0; i < items.length; i++) {
    const item = items[i];
    const preConsoleCount = consoleErrors.length;
    const prePageCount = pageErrors.length;

    await page.evaluate(({ q, meta }) => {
      window.__SET_WORKSPACE_QUESTION__(q, meta);
    }, {
      q: item.question,
      meta: { grade: item.grade, subject: item.subject, topic: item.topic, mode: 'practice' },
    });

    await page.waitForTimeout(60);

    const domCheck = await page.evaluate(() => {
      const katexErrors = document.querySelectorAll('.katex-error').length;
      const svgs = Array.from(document.querySelectorAll('svg'));
      const brokenSvgEls = svgs.filter((s) => {
        const r = s.getBoundingClientRect();
        return r.width === 0 || r.height === 0;
      });
      const brokenSvgs = brokenSvgEls.length;
      const brokenSvgDetails = brokenSvgEls.slice(0, 3).map((s) => ({
        tag: s.tagName,
        viewBox: s.getAttribute('viewBox'),
        widthAttr: s.getAttribute('width'),
        heightAttr: s.getAttribute('height'),
        className: s.getAttribute('class') || '',
        parentClass: s.parentElement ? (s.parentElement.getAttribute('class') || '') : '',
      }));
      // Mechanical SVG <text> bounding-box overlap & clipping detector (AUTO-3)
      let svgTextOverlaps = 0;
      let svgTextClipped = 0;
      for (const s of svgs) {
        const sr = s.getBoundingClientRect();
        if (sr.width < 80 || sr.height < 60) continue; // skip small UI icons
        const texts = Array.from(s.querySelectorAll('text')).map((t) => t.getBoundingClientRect()).filter((r) => r.width > 1 && r.height > 1);
        for (let a = 0; a < texts.length; a++) {
          const r1 = texts[a];
          if (r1.left < sr.left - 4 || r1.right > sr.right + 4 || r1.top < sr.top - 4 || r1.bottom > sr.bottom + 4) {
            svgTextClipped++;
          }
          for (let b = a + 1; b < texts.length; b++) {
            const r2 = texts[b];
            const ox = Math.min(r1.right, r2.right) - Math.max(r1.left, r2.left);
            const oy = Math.min(r1.bottom, r2.bottom) - Math.max(r1.top, r2.top);
            if (ox > 4 && oy > 4) {
              svgTextOverlaps++;
            }
          }
        }
      }
      const imgs = Array.from(document.querySelectorAll('img'));
      const brokenImgs = imgs.filter((img) => !img.complete || img.naturalWidth === 0).length;
      const overflowPx = Math.max(0, document.documentElement.scrollWidth - window.innerWidth);
      return { katexErrors, brokenSvgs, brokenSvgDetails, svgTextOverlaps, svgTextClipped, brokenImgs, overflowPx };
    });

    const newConsoleErrors = consoleErrors.slice(preConsoleCount);
    const newPageErrors = pageErrors.slice(prePageCount);

    const itemIssues = [];
    if (domCheck.katexErrors > 0) itemIssues.push(`KATEX_ERROR(${domCheck.katexErrors})`);
    if (domCheck.brokenSvgs > 0) itemIssues.push(`BROKEN_SVG(${domCheck.brokenSvgs})`);
    if (domCheck.brokenImgs > 0) itemIssues.push(`BROKEN_IMG(${domCheck.brokenImgs})`);
    if (domCheck.overflowPx > 24) itemIssues.push(`HORIZONTAL_OVERFLOW(${domCheck.overflowPx}px)`);
    if (newConsoleErrors.length > 0) itemIssues.push(`CONSOLE_ERROR(${newConsoleErrors.length})`);
    if (newPageErrors.length > 0) itemIssues.push(`PAGE_ERROR(${newPageErrors.length})`);

    const rec = {
      subject: item.subject,
      grade: item.grade,
      topic: item.topic,
      subskill: item.subskill,
      stage_a_flags: item.flags,
      dom: domCheck,
      issues: itemIssues,
      console_errors: newConsoleErrors,
      page_errors: newPageErrors,
    };
    results.push(rec);
    if (itemIssues.length > 0) {
      failures.push(rec);
    }
  }

  // Mobile 390x844 spot check across first 20 topics
  await page.setViewportSize({ width: 390, height: 844 });
  let mobileOverflows = 0;
  for (let i = 0; i < Math.min(20, items.length); i++) {
    const item = items[i];
    await page.evaluate(({ q, meta }) => {
      window.__SET_WORKSPACE_QUESTION__(q, meta);
    }, {
      q: item.question,
      meta: { grade: item.grade, subject: item.subject, topic: item.topic, mode: 'practice' },
    });
    await page.waitForTimeout(40);
    const overflowPx = await page.evaluate(() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth));
    if (overflowPx > 24) mobileOverflows++;
  }

  await browser.close();
  if (startedByUs && proc) proc.kill();

  const report = {
    timestamp_utc: new Date().toISOString(),
    items_checked: results.length,
    desktop_failures: failures.length,
    mobile_sample_overflows: mobileOverflows,
    failures,
  };
  fs.mkdirSync(path.dirname(OUT_JSON), { recursive: true });
  fs.writeFileSync(OUT_JSON, JSON.stringify(report, null, 2), 'utf-8');

  const rowsHtml = results.slice(0, 600).map((r) => `
    <tr style="background:${r.issues.length ? '#fee2e2' : '#ffffff'}">
      <td>${r.subject}</td><td>G${r.grade}</td><td>${r.topic}</td><td><code>${r.subskill}</code></td>
      <td>${r.dom.katexErrors}</td><td>${r.dom.brokenSvgs}</td><td>${r.dom.brokenImgs}</td>
      <td>${r.issues.join(', ') || 'OK'}</td>
    </tr>`).join('\n');

  const html = `<!doctype html><html><head><meta charset="utf-8"><title>PED-3 Visual & DOM Gallery</title>
  <style>body{font-family:system-ui,sans-serif;padding:24px;background:#f8fafc}table{border-collapse:collapse;width:100%;background:#fff}th,td{border:1px solid #e2e8f0;padding:6px 10px;font-size:12px;text-align:left}th{background:#0f172a;color:#fff}</style>
  </head><body><h1>PED-3 Playwright DOM, KaTeX & SVG Audit Gallery</h1>
  <p>Checked: <b>${results.length}</b> archetypes | Desktop DOM Failures: <b>${failures.length}</b> | Mobile 390px Sample Overflows: <b>${mobileOverflows}</b></p>
  <table><thead><tr><th>Subject</th><th>Grade</th><th>Topic</th><th>Subskill</th><th>KaTeX Err</th><th>Broken SVG</th><th>Broken Img</th><th>Status</th></tr></thead>
  <tbody>${rowsHtml}</tbody></table></body></html>`;
  fs.writeFileSync(OUT_HTML, html, 'utf-8');

  console.log(`[PED-3 STAGE C] Checked ${results.length} items | desktop_failures=${failures.length} | mobile_overflows=${mobileOverflows}`);
  console.log(`[PED-3 OUTPUT] JSON -> ${OUT_JSON}`);
  console.log(`[PED-3 OUTPUT] HTML -> ${OUT_HTML}`);
  process.exit(failures.length > 0 ? 1 : 0);
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
