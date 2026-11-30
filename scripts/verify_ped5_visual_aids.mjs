import { chromium } from 'playwright';

const HARNESS_URL = 'http://127.0.0.1:5173/?harness=universal_workspace';

const TEST_CASES = [
  { subject: 'Mathematics', grade: '11', topic: 'Exponents and surds', expectedLabel: 'Functions & Coefficients' },
  { subject: 'Life Sciences', grade: '12', topic: 'Human Reproduction', expectedLabel: '3D Meiosis & Chiasma' },
  { subject: 'Physical Sciences', grade: '11', topic: 'Electrostatics', expectedLabel: '3D Circuit Voltage' },
  { subject: 'Business Studies', grade: '10', topic: 'Forms of ownership', expectedLabel: 'Accounting & Business Atlas' },
];

(async () => {
  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu'],
  });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    const errors = [];
    page.on('pageerror', (e) => errors.push(e.message));

    await page.goto(HARNESS_URL, { waitUntil: 'commit', timeout: 90000 });
    await page.waitForSelector('[data-testid="universal-workspace-harness-ready"]', { timeout: 90000 });

    for (const tc of TEST_CASES) {
      await page.evaluate((t) => {
        window.__SET_WORKSPACE_QUESTION__({
          id: `ped5_${t.subject}_${t.topic}`,
          subskill: '01_visual_aid_check',
          question_type: 'paragraph',
          prompt: `Test visual aid routing for ${t.subject} Grade ${t.grade}: ${t.topic}`,
          correct_answer: '42',
          marks: 4,
        }, {
          grade: t.grade,
          subject: t.subject,
          topic: t.topic,
          mode: 'scaffold',
        });
      }, tc);

      const toggleBtn = page.locator('[data-testid="btn-toggle-visual-aid"]');
      await toggleBtn.waitFor({ state: 'visible', timeout: 15000 });
      const btnText = await toggleBtn.innerText();
      if (!btnText.includes(tc.expectedLabel)) {
        throw new Error(`FAIL [${tc.subject} - ${tc.topic}]: Expected companion label "${tc.expectedLabel}", got "${btnText}"`);
      }

      await toggleBtn.click();
      const drawer = page.locator('[data-testid="cognitive-sidecar-drawer"]');
      await drawer.waitFor({ state: 'visible', timeout: 15000 });
      await page.keyboard.press('Escape');
      await drawer.waitFor({ state: 'hidden', timeout: 10000 });
    }

    if (errors.length > 0) {
      throw new Error(`FAIL: Page errors during PED-5 visual aid check: ${errors.join(' | ')}`);
    }

    console.log(`[PED-5 PASS] Verified ${TEST_CASES.length}/4 previously unmapped topics now route directly to mapped Surface 2 Atlas/Simulator sidecars with 0 page errors.`);
  } finally {
    await browser.close();
  }
  process.exit(0);
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
