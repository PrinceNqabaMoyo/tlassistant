import { test, expect } from '@playwright/test';

/**
 * MV-11 Dynamic Post-Exam Triage & Cognitive Repair Gate
 * ======================================================
 * Enforces:
 * 1. Post-Exam Triage Modal is triggered from failed assessment mode.
 * 2. Zero Hardcoded VAT Math: A Mathematics / Science triage session
 *    renders the dynamic topic context (Trigonometry) without leaking R1,150 VAT.
 * 3. Step 1 (Conflict Probe): Interactive option selection and realization check.
 * 4. Step 2 (SimuLearn Micro-Replay): Canonical solution step cards.
 * 5. Step 3 (Verification Drills): Live response input and certification.
 */
test.describe('MV-11: Dynamic Post-Exam Triage & Cognitive Repair Gate', () => {
  test.setTimeout(90000);
  const targetBaseUrl = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';
  const harnessUrl = `${targetBaseUrl}/?harness=universal_workspace`;

  const examQuestion = {
    id: 'q_mv11_trig_exam_1',
    subskill: '02_trig_reduction_formulae',
    modality: 'math',
    question_type: 'math_short',
    prompt: 'Simplify $\\cos(180^\\circ - x) + \\sin(90^\\circ - x)$.',
    correct_answer: '0',
    marks: 5,
    misconception_tags: ['sign_error_in_second_quadrant'],
    worked_solution: 'Step 1: cos(180 - x) = -cos(x).\nStep 2: sin(90 - x) = cos(x).\nStep 3: -cos(x) + cos(x) = 0.',
  };

  test('Dynamic Triage Modal Launch, Zero Hardcoded VAT Math, and 3-Step Cognitive Repair', async ({ page }) => {
    await page.goto(harnessUrl, { waitUntil: 'domcontentloaded' });
    await expect(page.locator('[data-testid="universal-workspace-harness-ready"]')).toBeVisible();
    await page.waitForFunction(() => typeof window.__SET_WORKSPACE_QUESTION__ === 'function');

    // Mount exam question in assessment mode
    await page.evaluate((q) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '11',
        subject: 'Mathematics',
        topic: 'Trigonometry',
        mode: 'assessment',
      });
    }, examQuestion);

    await expect(page.locator('[data-testid="exam-timer-display"]')).toBeVisible();

    // Submit an incorrect answer ('2') to trigger failed exam score
    await page.locator('[data-testid="input-math-answer"]').fill('2');
    await page.locator('[data-testid="btn-check-answer"]').click();

    // Verify marks awarded banner and 5-min triage trigger button appear
    await expect(page.locator('[data-testid="banner-marks-awarded"]')).toBeVisible();
    await expect(page.locator('[data-testid="btn-open-triage-modal"]')).toBeVisible();

    // Launch Post-Exam Triage Modal
    await page.locator('[data-testid="btn-open-triage-modal"]').click();

    // ─── SCREEN 1: AUTOPSY OVERVIEW ───
    await expect(page.locator('text=Post-Exam Triage Report')).toBeVisible();
    await expect(page.locator('code:has-text("sign_error_in_second_quadrant")')).toBeVisible();
    await expect(page.locator('h2:has-text("Trigonometry")')).toBeVisible();

    // Verify ZERO hardcoded VAT math leaks on Screen 1
    const modalTextScreen1 = await page.locator('body').innerText();
    expect(modalTextScreen1).not.toContain('R1,150');
    expect(modalTextScreen1).not.toContain('Cash sales of R2,300');

    // Click Launch 5-Min Fix Drill
    await page.locator('button:has-text("Launch 5-Min Fix Drill")').click();

    // ─── SCREEN 2: STEP 1 - COGNITIVE CONFLICT PROBE ───
    await expect(page.locator('text=Step 1 of 3: Cognitive Conflict Probe')).toBeVisible();
    await expect(page.locator('text=Examine This Trigonometry Contradiction:')).toBeVisible();

    // Verify ZERO hardcoded VAT math leaks on Screen 2
    const modalTextScreen2 = await page.locator('body').innerText();
    expect(modalTextScreen2).not.toContain('R1,150');
    expect(modalTextScreen2).not.toContain('15% VAT');

    // Select Option A and verify realization
    await page.locator('button:has-text("Governing Principle")').click();
    await page.locator('button:has-text("Verify Realization")').click();
    await expect(page.locator('text=Schema Conflict Discovered!')).toBeVisible();

    // Proceed to Step 2
    await page.locator('button:has-text("Proceed to SimuLearn Micro-Replay")').click();

    // ─── SCREEN 3: STEP 2 - SIMULEARN SOLUTION REPLAY ───
    await expect(page.locator('text=Step 2 of 3: SimuLearn Canonical Rule Replay')).toBeVisible();
    await expect(page.locator('text=Trigonometry: Canonical Solution Replay')).toBeVisible();
    await expect(page.locator('text=Step 1: cos(180 - x)')).toBeVisible();

    // Proceed to Step 3
    await page.locator('button:has-text("Ready for Verification Pair")').click();

    // ─── SCREEN 4: STEP 3 - VERIFICATION DRILLS ───
    await expect(page.locator('text=Step 3 of 3: Isomorphic Verification Drills')).toBeVisible();
    await expect(page.locator('text=Drill 1: Trigonometry Core Rule')).toBeVisible();

    // Fill verification inputs and submit
    const inputs = page.locator('input[placeholder="Enter your calculation or response..."]');
    await inputs.nth(0).fill('-cos(x) + cos(x)');
    await inputs.nth(1).fill('0');
    await page.locator('button:has-text("Verify & Certify Remediation")').click();

    // ─── SCREEN 5: RESOLVED CELEBRATION ───
    await expect(page.locator('text=Misconception Cleared!')).toBeVisible();
    await expect(page.locator('text=Mastery Milestone Verified')).toBeVisible();
  });
});
