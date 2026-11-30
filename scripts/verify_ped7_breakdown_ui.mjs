import { chromium } from 'playwright';
import { execSync } from 'node:child_process';

const HARNESS_URL = 'http://127.0.0.1:5173/?harness=universal_workspace';

function getRealBackendPartialResult() {
  const py = `import asyncio, json, sys; sys.path.insert(0, 'caps-ai-backend'); from app.services.evaluation_service import grade_submission; q={'id':'q_ped7_ui','question_type':'calc','prompt':'Solve for x: 3x + 5 = 20. Show intermediate working.','correct_answer':'5','marks':3,'marking_schema':{'total_marks':3,'marking_points':[{'id':'mp1','desc':'Subtract 5 from both sides: 3x = 15','marks':2,'mark_type':'M','target_val':'15'},{'id':'mp2','desc':'Divide by 3 to obtain x = 5','marks':1,'mark_type':'A','target_val':'5'}]}}; r=asyncio.run(grade_submission([q], {'q_ped7_ui':'3x = 15\\nx = 4'}))['results']['q_ped7_ui']; print(json.dumps({'question':q,'result':r}))`;
  const out = execSync(`python -c "${py}"`, { encoding: 'utf-8', maxBuffer: 5 * 1024 * 1024 });
  return JSON.parse(out.trim().split('\n').pop());
}

(async () => {
  const { question, result } = getRealBackendPartialResult();
  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu'],
  });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    await page.goto(HARNESS_URL, { waitUntil: 'commit', timeout: 90000 });
    await page.waitForSelector('[data-testid="universal-workspace-harness-ready"]', { timeout: 90000 });

    await page.evaluate(({ q, res }) => {
      window.__SET_WORKSPACE_QUESTION__(q, { grade: '8', subject: 'Mathematics', topic: 'Equations', mode: 'scaffold' });
      window.__SET_WORKSPACE_RESULT__(res);
    }, { q: question, res: result });

    const panel = page.locator('[data-testid="marking-breakdown-panel"]');
    await panel.waitFor({ state: 'visible', timeout: 15000 });
    const mp1Text = await page.locator('[data-testid="marking-point-mp1"]').innerText();
    const mp2Text = await page.locator('[data-testid="marking-point-mp2"]').innerText();

    if (!mp1Text.includes('[M]') || !mp1Text.includes('2/2')) {
      throw new Error(`FAIL: Expected [M] and 2/2 on mp1, got: ${mp1Text}`);
    }
    if (!mp2Text.includes('[A]') || !mp2Text.includes('0/1')) {
      throw new Error(`FAIL: Expected [A] and 0/1 on mp2, got: ${mp2Text}`);
    }

    console.log('[PED-7 UI PASS] UniversalWorkspace rendered live marking_breakdown panel with [M] ✓ 2/2 and [A] ✗ 0/1 badges.');
  } finally {
    await browser.close();
  }
  process.exit(0);
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
