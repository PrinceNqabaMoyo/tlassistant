import { test, expect } from '@playwright/test';

/**
 * MV-10 Sequential Hint Tier Unlocking & Practice 1-Retry State Machine Gate
 * =========================================================================
 * Enforces:
 * 1. Scaffold Mode Sequential Unlocking:
 *    - Tier 1 is unlocked by default.
 *    - Tier 2 is disabled until Tier 1 is clicked.
 *    - Tier 3 is disabled until Tier 2 is clicked.
 * 2. Practice Mode Unassisted Attempt 1:
 *    - Hints cannot be toggled before submission on Attempt 1 (shows gate notice).
 * 3. Practice Mode Guided 1-Retry Repair:
 *    - On 1st incorrect submission, `banner-practice-retry` mounts.
 *    - Full memorandum remains strictly locked (count === 0).
 *    - Hints Drawer unlocks Tiers 1 and 2 (Tier 3 locked).
 * 4. Practice Mode Attempt 2 Completion:
 *    - On submitting Attempt 2, full memorandum unlocks.
 *    - Telemetry records `attempt_no: 2` and `is_unassisted_success: false`.
 */
test.describe('MV-10: Sequential Hint Tier Gating & Practice 1-Retry State Machine', () => {
  test.setTimeout(90000);
  const targetBaseUrl = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';
  const harnessUrl = `${targetBaseUrl}/?harness=universal_workspace`;

  const testQuestion = {
    id: 'q_mv10_progression_1',
    subskill: '01_trig_special_angles',
    modality: 'math',
    question_type: 'math_short',
    prompt: 'Calculate $\\cos(60^\\circ) + \\sin(30^\\circ)$.',
    correct_answer: '1',
    marks: 4,
    hints: {
      tier_1: 'Recall the special angle values from the 30-60-90 standard right-angled triangle.',
      tier_2: 'The governing ratio states that cos(60) = 1/2 and sin(30) = 1/2.',
      tier_3: 'Substitute the two half values: 1/2 + 1/2 to compute the sum.',
    },
    worked_solution: 'cos(60) = 0.5, sin(30) = 0.5. 0.5 + 0.5 = 1.',
  };

  test('Scaffold Sequential Unlocking (T1 -> T2 -> T3) and Practice 1-Retry Guided Repair', async ({ page }) => {
    await page.goto(harnessUrl, { waitUntil: 'domcontentloaded' });
    await expect(page.locator('[data-testid="universal-workspace-harness-ready"]')).toBeVisible();
    await page.waitForFunction(() => typeof window.__SET_WORKSPACE_QUESTION__ === 'function');

    // ─── PART 1: SCAFFOLD MODE SEQUENTIAL UNLOCKING ───
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'scaffold',
      });
    }, testQuestion);

    await expect(page.locator('[data-testid="question-surface"]')).toBeVisible();
    await page.locator('[data-testid="btn-toggle-hints"]').click();

    // Verify Tier 1 is enabled, Tier 2 & 3 are disabled
    await expect(page.locator('[data-testid="btn-hint-tier-1"]')).toBeEnabled();
    await expect(page.locator('[data-testid="btn-hint-tier-2"]')).toBeDisabled();
    await expect(page.locator('[data-testid="btn-hint-tier-3"]')).toBeDisabled();

    // Click Tier 1 -> Tier 2 must unlock
    await page.locator('[data-testid="btn-hint-tier-1"]').click();
    await expect(page.locator('[data-testid="btn-hint-tier-2"]')).toBeEnabled();
    await expect(page.locator('[data-testid="btn-hint-tier-3"]')).toBeDisabled();

    // Click Tier 2 -> Tier 3 must unlock
    await page.locator('[data-testid="btn-hint-tier-2"]').click();
    await expect(page.locator('[data-testid="btn-hint-tier-3"]')).toBeEnabled();

    // Click Tier 3 -> renders Tier 3 content
    await page.locator('[data-testid="btn-hint-tier-3"]').click();
    await expect(page.locator('body')).toContainText('Substitute the two half values');

    // ─── PART 2: PRACTICE MODE UNASSISTED ATTEMPT 1 & 1-RETRY REPAIR ───
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__({ ...q, id: 'q_mv10_practice_1' }, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'practice',
      });
    }, testQuestion);

    // Attempt 1: Clicking hints button displays unassisted gate guidance
    await page.locator('[data-testid="btn-toggle-hints"]').click();
    await expect(page.locator('text=Practice Mode is unassisted on Attempt 1')).toBeVisible();
    await expect(page.locator('[data-testid="btn-view-full-memo"]')).toHaveCount(0);

    // Enter incorrect answer '999' on Attempt 1 and submit
    await page.locator('[data-testid="input-math-answer"]').fill('999');
    await page.locator('[data-testid="btn-check-answer"]').click();

    // Assert Attempt 1 failure transitions into Practice Retry Mode
    await expect(page.locator('[data-testid="banner-practice-retry"]')).toBeVisible();
    await expect(page.locator('[data-testid="btn-view-full-memo"]')).toHaveCount(0);

    // Hints Drawer is auto-opened: Tier 1 & 2 available, Tier 3 locked
    await expect(page.locator('[data-testid="btn-hint-tier-1"]')).toBeEnabled();
    await expect(page.locator('[data-testid="btn-hint-tier-2"]')).toBeEnabled();
    await expect(page.locator('[data-testid="btn-hint-tier-3"]')).toBeDisabled();

    // Review Tier 2 hint
    await page.locator('[data-testid="btn-hint-tier-2"]').click();
    await expect(page.locator('body')).toContainText('cos(60) = 1/2');

    // Enter correct answer '1' on Attempt 2 and submit retry
    await page.locator('[data-testid="input-math-answer"]').fill('1');
    await page.locator('[data-testid="btn-check-answer"]').click();

    // Post-submit on Attempt 2: Marks banner and full memorandum unlock!
    await expect(page.locator('[data-testid="banner-marks-awarded"]')).toBeVisible();
    await expect(page.locator('[data-testid="btn-view-full-memo"]')).toBeVisible();

    // Telemetry check: Attempt 2 was assisted
    const telemetry = await page.evaluate(() => window.__FUNDILE_LAST_HINT_TELEMETRY__);
    expect(telemetry).toBeTruthy();
    expect(telemetry.attempt_no).toBe(2);
    expect(telemetry.is_unassisted_success).toBe(false);

    // Open memorandum and verify full solution
    await page.locator('[data-testid="btn-view-full-memo"]').click();
    await expect(page.locator('[data-testid="panel-full-memo"]')).toBeVisible();
    await expect(page.locator('[data-testid="panel-full-memo"]')).toContainText('cos(60) = 0.5');
  });
});
