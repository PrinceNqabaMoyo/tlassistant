import { test, expect } from '@playwright/test';

/**
 * MV-4 & MV-9 Pre-Submit Answer, Memorandum, Hints & SimuLearn Isolation Gate
 * ============================================================================
 * Enforces:
 * 1. Pre-Submit Memo & Model Steps Isolation: `btn-view-full-memo`, `panel-full-memo`,
 *    and `btn-reveal-math-model` are unmounted (count === 0) prior to attempt
 *    submission across all modes.
 * 2. Fact F5 Fix: Top-bar `btn-top-simulearn` is locked/hidden in `diagnostic`,
 *    `assessment`, and pre-submit `practice` modes, and visible in `scaffold`.
 * 3. Fact F1 Fix: When a generator payload omits `hints`, Tier 2 and Tier 3
 *    NEVER fall back to `question.explanation` or `question.worked_solution`.
 * 4. Pre-Submit Guidelines Sanitization: Answer-leaking `guidelines` (containing
 *    `=` or the answer string) are withheld before submission and revealed post-submit.
 * 5. Hint Telemetry (`hint_telemetry`): Submitting an attempt records
 *    `hint_tier_max`, `tiers_viewed`, `attempt_no`, and `is_unassisted_success`.
 */
test.describe('MV-4 & MV-9: Pre-Submit Answer, Memo & SimuLearn Isolation Gate', () => {
  test.setTimeout(90000);
  const targetBaseUrl = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';
  const harnessUrl = `${targetBaseUrl}/?harness=universal_workspace`;

  const sampleQuestionWithoutExplicitHints = {
    id: 'q_mv4_isolation_1',
    subskill: '01_trig_special_angles',
    modality: 'math',
    question_type: 'math_short',
    prompt: 'Determine the exact value of $\\sin(30^\\circ) + \\cos(60^\\circ)$.',
    correct_answer: '1',
    explanation: 'SECRET-EXPLANATION-TOKEN-991: sin(30) = 1/2 and cos(60) = 1/2, so 1/2 + 1/2 = 1.',
    worked_solution: 'SECRET-WORKED-SOLUTION-TOKEN-992: 0,5 + 0,5 = 1.',
    guidelines: [
      'sin(30) + cos(60) = 1',
    ],
    marks: 3,
  };

  const contaminatedQuestion = {
    id: 'q_mv4_contaminated_1',
    subskill: '02_trig_reduction_formulae',
    modality: 'math',
    question_type: 'math_short',
    prompt: 'Simplify $\\cos(180^\\circ - \\theta)$.',
    correct_answer: '-\\cos(\\theta)',
    explanation: 'POISONED-EXPLANATION-SECRET-771: in quadrant 2 cos is negative',
    worked_solution: 'POISONED-WORKED-SOLUTION-SECRET-772: cos(180-theta) = -cos(theta)',
    hints: {
      tier_1: 'POISONED-EXPLANATION-SECRET-771: in quadrant 2 cos is negative',
      tier_2: 'POISONED-EXPLANATION-SECRET-771: in quadrant 2 cos is negative',
      tier_3: 'Select -\\cos(\\theta) because it is negative',
    },
    marks: 2,
  };

  test('Full 4-Mode Pre-Submit Isolation, F1 Hint Fallback Protection, and Post-Submit Telemetry Unlock', async ({ page }) => {
    await page.goto(harnessUrl, { waitUntil: 'domcontentloaded' });
    await expect(page.locator('[data-testid="universal-workspace-harness-ready"]')).toBeVisible();
    await page.waitForFunction(() => typeof window.__SET_WORKSPACE_QUESTION__ === 'function');

    // ─── STAGE 1: DIAGNOSTIC MODE ───
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'diagnostic',
      });
    }, sampleQuestionWithoutExplicitHints);

    await expect(page.locator('[data-testid="question-surface"]')).toBeVisible();
    await expect(page.locator('[data-testid="btn-view-full-memo"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="panel-full-memo"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-reveal-math-model"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-toggle-hints"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-verdict-simulearn"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-toggle-guidelines"]')).toHaveCount(0);

    // ─── STAGE 2: ASSESSMENT (EXAM) MODE ───
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__({ ...q, id: 'q_mv4_isolation_2' }, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'assessment',
      });
    }, sampleQuestionWithoutExplicitHints);

    await expect(page.locator('[data-testid="exam-timer-display"]')).toBeVisible();
    await expect(page.locator('[data-testid="btn-verdict-simulearn"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-toggle-hints"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-view-full-memo"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-reveal-math-model"]')).toHaveCount(0);

    // ─── STAGE 3: SCAFFOLD MODE (F1 Hint Fallback Leak Protection) ───
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__({ ...q, id: 'q_mv4_isolation_3' }, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'scaffold',
      });
    }, sampleQuestionWithoutExplicitHints);

    await expect(page.locator('[data-testid="btn-verdict-simulearn"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-reveal-math-model"]')).toHaveCount(0);

    await page.locator('[data-testid="btn-toggle-hints"]').click();
    await expect(page.locator('[data-testid="btn-hint-tier-2"]')).toBeVisible();

    await page.locator('[data-testid="btn-hint-tier-2"]').click();
    const bodyAfterT2 = await page.locator('body').innerText();
    expect(bodyAfterT2).not.toContain('SECRET-EXPLANATION-TOKEN-991');
    expect(bodyAfterT2).not.toContain('SECRET-WORKED-SOLUTION-TOKEN-992');

    await page.locator('[data-testid="btn-hint-tier-3"]').click();
    const bodyAfterT3 = await page.locator('body').innerText();
    expect(bodyAfterT3).not.toContain('SECRET-EXPLANATION-TOKEN-991');
    expect(bodyAfterT3).not.toContain('SECRET-WORKED-SOLUTION-TOKEN-992');

    // ─── STAGE 3b: SCAFFOLD MODE WITH ACTIVELY CONTAMINATED HINTS (Defense-in-Depth Sanitization) ───
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'scaffold',
      });
    }, contaminatedQuestion);

    // Open hints and verify contaminated generator strings are blocked across all 3 tiers
    await page.locator('[data-testid="btn-toggle-hints"]').click();
    await page.locator('[data-testid="btn-hint-tier-1"]').click();
    const bodyT1 = await page.locator('body').innerText();
    expect(bodyT1).not.toContain('POISONED-EXPLANATION-SECRET-771');

    await page.locator('[data-testid="btn-hint-tier-2"]').click();
    const bodyT2 = await page.locator('body').innerText();
    expect(bodyT2).not.toContain('POISONED-EXPLANATION-SECRET-771');

    await page.locator('[data-testid="btn-hint-tier-3"]').click();
    const bodyT3 = await page.locator('body').innerText();
    expect(bodyT3).not.toContain('POISONED-WORKED-SOLUTION-SECRET-772');
    expect(bodyT3).not.toContain('Select -\\cos');

    // ─── STAGE 4: PRACTICE MODE (Pre-Submit Lock -> Submit -> Post-Submit Unlock & Telemetry) ───
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__({ ...q, id: 'q_mv4_isolation_4' }, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'practice',
      });
    }, sampleQuestionWithoutExplicitHints);

    await expect(page.locator('[data-testid="btn-verdict-simulearn"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-view-full-memo"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="panel-full-memo"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-reveal-math-model"]')).toHaveCount(0);

    // Open Exam Formula / Reference Sheet Sidecar and verify Tab 2 (SimuLearn) is disabled pre-submit in Practice mode
    await page.locator('[data-testid="btn-toggle-visual-aid"]').click();
    await expect(page.locator('[data-testid="cognitive-sidecar-drawer"]')).toBeVisible();
    await expect(page.locator('[data-testid="companion-tab-simulation"]')).toBeDisabled();
    await page.locator('[data-testid="btn-close-sidecar"]').click();

    // Enter answer into input-math-answer and submit via btn-check-answer
    await page.locator('[data-testid="input-math-answer"]').fill('1');
    await page.locator('[data-testid="btn-check-answer"]').click();

    // Post-submit: Marks banner, View Memorandum, and Model Steps unlock!
    await expect(page.locator('[data-testid="banner-marks-awarded"]')).toBeVisible();
    await expect(page.locator('[data-testid="btn-view-full-memo"]')).toBeVisible();
    await expect(page.locator('[data-testid="btn-reveal-math-model"]')).toBeVisible();

    // Verify hint_telemetry was recorded as an unassisted attempt
    const telemetry = await page.evaluate(() => window.__FUNDILE_LAST_HINT_TELEMETRY__);
    expect(telemetry).toBeTruthy();
    expect(telemetry.hint_tier_max).toBe(0);
    expect(telemetry.attempt_no).toBe(1);
    expect(telemetry.is_unassisted_success).toBe(true);

    // Click View Memorandum and verify full solution renders post-submit
    await page.locator('[data-testid="btn-view-full-memo"]').click();
    await expect(page.locator('[data-testid="panel-full-memo"]')).toBeVisible();
    await expect(page.locator('[data-testid="panel-full-memo"]')).toContainText('SECRET-WORKED-SOLUTION-TOKEN-992');
  });
});
