import { chromium } from 'playwright';
import { execSync, spawn } from 'node:child_process';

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
  const proc = spawn('npm.cmd', ['run', 'dev'], {
    cwd: process.cwd(),
    shell: true,
    stdio: 'ignore',
  });
  for (let i = 0; i < 60; i++) {
    await new Promise((r) => setTimeout(r, 1000));
    if (await isServerUp(HARNESS_URL)) {
      return { startedByUs: true, proc };
    }
  }
  proc.kill();
  throw new Error('Vite dev server did not start on 127.0.0.1:5173 within 60s');
}

function generateRealQuestion(seed) {
  const py = `import json, sys; sys.path.insert(0, 'caps-ai-backend'); from app.services.generator_registry import generate_variant; q = generate_variant(topic='Functions and relationships 2', subskill='01_table_linear_forward_fill_consecutive_x', grade='7', subject='Mathematics', seed=${seed}, count=1)[0]; q['seed'] = ${seed}; print(json.dumps(q))`;
  const out = execSync(`python -c "${py}"`, {
    encoding: 'utf-8',
    maxBuffer: 10 * 1024 * 1024,
  });
  return JSON.parse(out.trim().split('\n').pop());
}

(async () => {
  const q1 = generateRealQuestion(101);
  const q2 = generateRealQuestion(217);

  if (q1.prompt === q2.prompt) {
    throw new Error('FAIL: Seed 101 and Seed 217 produced identical prompts (zero entropy)!');
  }
  if (q1.subskill !== '01_table_linear_forward_fill_consecutive_x' || q2.subskill !== q1.subskill) {
    throw new Error(`FAIL: Subskill mismatch: ${q1.subskill} vs ${q2.subskill}`);
  }

  const { startedByUs, proc } = await ensureDevServer();
  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu'],
  });
  try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  await page.goto(HARNESS_URL, { waitUntil: 'commit', timeout: 90000 });
  await page.waitForSelector('[data-testid="universal-workspace-harness-ready"]', { timeout: 90000 });

  // Mount q1 in scaffold mode and wire onNext to return q2 when called with same subskill & different seed
  await page.evaluate(({ firstQ, secondQ }) => {
    window.__CAPTURED_NEXT_OPTS__ = null;
    window.__ON_NEXT_WORKSPACE_QUESTION__ = async (opts) => {
      window.__CAPTURED_NEXT_OPTS__ = opts;
      return secondQ;
    };
    window.__SET_WORKSPACE_QUESTION__(firstQ, {
      grade: '7',
      subject: 'Mathematics',
      topic: 'Functions and relationships 2',
      mode: 'scaffold',
    });
  }, { firstQ: q1, secondQ: q2 });

  await page.waitForSelector('[data-testid="btn-top-simulearn"]', { state: 'visible', timeout: 15000 });
  const initialPromptText = await page.locator('[data-testid="question-surface"]').innerText();

  // Open SimuLearn
  await page.click('[data-testid="btn-top-simulearn"]');
  const modal = page.locator('[data-testid="modal-simulearn-player"]');
  await modal.waitFor({ state: 'visible', timeout: 15000 });

  const simuArch = await modal.getAttribute('data-simulearn-archetype');
  if (simuArch !== '01_table_linear_forward_fill_consecutive_x') {
    throw new Error(`FAIL: Expected SimuLearn archetype 01_table_linear_forward_fill_consecutive_x, got ${simuArch}`);
  }

  // Complete SimuLearn -> triggers same-subskill fresh-seed retry
  await page.click('[data-testid="btn-simulearn-complete"]');
  await modal.waitFor({ state: 'hidden', timeout: 10000 });

  const retryBanner = page.locator('[data-testid="banner-simulearn-fresh-variant"]');
  await retryBanner.waitFor({ state: 'visible', timeout: 10000 });

  const capturedOpts = await page.evaluate(() => window.__CAPTURED_NEXT_OPTS__);
  const nextPromptText = await page.locator('[data-testid="question-surface"]').innerText();

  if (!capturedOpts || capturedOpts.subskill !== '01_table_linear_forward_fill_consecutive_x') {
    throw new Error(`FAIL: onNext did not request same subskill. Got: ${JSON.stringify(capturedOpts)}`);
  }
  if (capturedOpts.seed === 101 || capturedOpts.excludeSeed !== 101) {
    throw new Error(`FAIL: onNext did not request distinct seed excluding 101. Got: ${JSON.stringify(capturedOpts)}`);
  }
  if (nextPromptText === initialPromptText) {
    throw new Error('FAIL: Workspace surface did not update to fresh variant prompt after SimuLearn completion!');
  }

  console.log('[PED-4 PASS] Question-driven SimuLearn replayed active subskill and onComplete served same subskill with distinct seed & distinct prompt.');
  console.log(`  subskill=${capturedOpts.subskill} | excludeSeed=${capturedOpts.excludeSeed} | nextSeed=${capturedOpts.seed}`);
  } finally {
    await browser.close();
    if (startedByUs && proc) proc.kill();
  }
  process.exit(0);
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
