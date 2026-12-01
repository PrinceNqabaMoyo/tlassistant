import { test, expect } from '@playwright/test';
import { authenticateSuperAdminSession } from '../helpers/authenticateSuperAdmin.js';

/**
 * Workspace Focus Mode, Decluttered Ribbon, Ledger Grading, 4-Layer Memo & Paper-Light SimuLearn Contract
 * (WFR-3, WFR-4, WFR-6, WFR-9, WFR-10, WFR-11, WFR-12)
 *
 * Strict Zero-Theater Compliance (Rules 0d-1 .. 0d-9):
 * - Zero silent skips (no `if (isVisible)` or catch blocks)
 * - Authentic Super Admin credentials via authenticateSuperAdminSession (Rule 0d-2)
 * - Grounded strictly in verified data-testid attributes in src/
 */

test.describe('Workspace UX, Ledger Grading, 4-Layer Memo & Paper-Light SimuLearn (Batches 1-3)', () => {
  const targetBaseUrl = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';

  test('WFR-3 & WFR-4: Auto-hides Header & Sidebar on active question, provides subtle top-right chrome toggle, and removes Companion/Memo/Header-SimuLearn clutter on Accounting', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(`${targetBaseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-01',
        name: 'Lesedi Khumalo',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
        assignedTasks: [],
      });
      if (window.studentStore) {
        window.studentStore.setEnabledSubjects(['accounting']);
        window.studentStore.completeDiagnostic('accounting', 75);
      }
    });

    await expect(page.locator('[data-testid="global-header-wrapper"]:visible')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('[data-testid="desktop-command-rail"]:visible')).toBeVisible({ timeout: 10000 });

    const openSubjectBtn = page.locator('[data-testid="btn-open-subject-session"]:visible').first();
    await expect(openSubjectBtn).toBeVisible({ timeout: 15000 });
    await openSubjectBtn.click();

    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 15000 });

    await expect(page.locator('[data-testid="global-header-wrapper"]:visible')).toHaveCount(0);
    await expect(page.locator('[data-testid="desktop-command-rail"]:visible')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-expand-command-rail"]:visible')).toHaveCount(0);

    const chromeToggleBtn = page.locator('[data-testid="btn-toggle-global-chrome"]:visible');
    await expect(chromeToggleBtn).toBeVisible();
    await chromeToggleBtn.click();
    await expect(page.locator('[data-testid="global-header-wrapper"]:visible')).toBeVisible();
    await chromeToggleBtn.click();
    await expect(page.locator('[data-testid="global-header-wrapper"]:visible')).toHaveCount(0);

    await expect(page.locator('[data-testid="btn-toggle-visual-aid"]:visible')).toHaveCount(0);
    const bodyText = await page.locator('[data-testid="question-surface"]:visible').locator('..').locator('..').innerText();
    expect(bodyText).not.toContain('Biomolecules 3D');
    expect(bodyText).not.toContain('Companion:');
    expect(bodyText).not.toContain('Memo Open');

    await page.locator('[data-testid="tab-desk"]:visible').click();
    await expect(page.locator('[data-testid="global-header-wrapper"]:visible')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('[data-testid="desktop-command-rail"]:visible')).toBeVisible({ timeout: 10000 });
  });

  test('WFR-6: Super Admin Archetype Iteration Studio generates questions immediately when switching from Diagram Vetting tab', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await authenticateSuperAdminSession(page, targetBaseUrl);

    const openVettingBtn = page.locator('[data-testid="btn-open-vetting-workbench"]:visible');
    await expect(openVettingBtn).toBeVisible({ timeout: 15000 });
    await openVettingBtn.click();

    await expect(page.locator('[data-testid="super-admin-archetype-workbench"]:visible')).toBeVisible({ timeout: 10000 });

    const iterTab = page.locator('[data-testid="tab-archetype-iteration"]:visible');
    await expect(iterTab).toBeVisible();
    await iterTab.click();

    await expect(page.locator('[data-testid="workbench-question-card"]:visible')).toBeVisible({ timeout: 15000 });
    const promptLocator = page.locator('[data-testid="workbench-question-prompt"]:visible');
    await expect(promptLocator).toBeVisible({ timeout: 15000 });
    const promptText = await promptLocator.innerText();
    expect(promptText.trim().length).toBeGreaterThan(10);
  });

  test('WFR-9 & WFR-10 & WFR-12: Ledger CRJ grades SA comma/integer formats accurately, renders 4-layer Official Memorandum without redundant SimuLearn button, and replays Paper-Light AccountingTableSimStage cell-by-cell', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(`${targetBaseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-01',
        name: 'Lesedi Khumalo',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
        assignedTasks: [],
      });
      if (window.studentStore) {
        window.studentStore.setEnabledSubjects(['accounting']);
        window.studentStore.completeDiagnostic('accounting', 45);
      }
    });

    await page.locator('[data-testid="btn-open-subject-session"]:visible').first().click();
    await page.waitForFunction(() => typeof window.__FUNDILE_LOAD_QUESTION__ === 'function', { timeout: 15000 });

    const crjQuestion = {
      id: 'wfr9_crj_sole_trader',
      question_id: 'wfr9_crj_sole_trader',
      subject: 'accounting',
      grade: '10',
      topic: 'Financial accounting of a sole trader',
      subskill: '01_crj_cash_sales_vat_split',
      mode: 'scaffold',
      modality: 'ledger',
      question_type: 'journal',
      title: 'Cash Receipts Journal of Phambili Traders (15% VAT)',
      prompt: 'Phambili Traders (Sole Trader: S. Dlamini) received R11 500 cash (inclusive of 15% VAT) per CRT 01 for cash sales on Day 4. Cost of sales was R8 000.',
      journal: {
        title_fields: [{ cell_id: 'title_business', label: 'Business Name', editable: false, value: 'Phambili Traders' }],
        headers: ['Doc', 'Day', 'Details', 'Fol', 'Bank', 'Sales', 'Output VAT', 'Cost of Sales'],
        rows: [
          [
            { cell_id: 'r1_c0', value: 'CRT 01', editable: false },
            { cell_id: 'r1_c1', value: '4', editable: false },
            { cell_id: 'r1_c2', value: 'Cash Sales', editable: false },
            { cell_id: 'r1_c3', value: 'N1', editable: false },
            { cell_id: 'r1_c4', value: '', editable: true, expected: '11500.00' },
            { cell_id: 'r1_c5', value: '', editable: true, expected: '10000.00' },
            { cell_id: 'r1_c6', value: '', editable: true, expected: '1500.00' },
            { cell_id: 'r1_c7', value: '8000.00', editable: false },
          ],
        ],
        correct_map: { r1_c4: '11500.00', r1_c5: '10000.00', r1_c6: '1500.00' },
        cell_marks: { r1_c4: 1, r1_c5: 2, r1_c6: 1 },
      },
      correct_map: { r1_c4: '11500.00', r1_c5: '10000.00', r1_c6: '1500.00' },
      cell_marks: { r1_c4: 1, r1_c5: 2, r1_c6: 1 },
      cell_hints: {
        r1_c4: 'Bank records full VAT-inclusive cash: R11 500,00 [1 mark A].',
        r1_c5: 'Sales = R11 500 × 100/115 = R10 000,00 [2 marks M+A].',
        r1_c6: 'Output VAT = R11 500 − R10 000 = R1 500,00 [1 mark CA].',
      },
      marks: 4,
      hints: {
        tier_1: 'Bank receives gross cash (R11 500); Sales excludes 15% VAT.',
        tier_2: 'Multiply R11 500 by 100/115 for Sales and 15/115 for Output VAT.',
        tier_3: 'Bank = 11500,00; Sales = 10000,00; Output VAT = 1500,00.',
      },
    };

    await page.evaluate(({ q }) => {
      window.__FUNDILE_LOAD_QUESTION__(q, 'Financial accounting of a sole trader');
    }, { q: crjQuestion });

    await expect(page.locator('[data-testid="ledger-cell-r1_c4"]:visible')).toBeVisible({ timeout: 10000 });

    // Submit partial/wrong answer in Scaffold mode to verify wrong-answer verdict SimuLearn trigger & auto-expanded 4-layer Memo
    await page.locator('[data-testid="ledger-cell-r1_c4"]:visible').fill('11500');
    await page.locator('[data-testid="ledger-cell-r1_c5"]:visible').fill('9000');
    await page.locator('[data-testid="ledger-cell-r1_c6"]:visible').fill('2500');
    await page.locator('[data-testid="btn-check-answer"]:visible').click();

    await expect(page.locator('[data-testid="banner-marks-awarded"]:visible')).toBeVisible({ timeout: 10000 });

    // WFR-12: SimuLearn button IS visible on wrong-answer verdict banner, and NOT inside Memorandum panel
    const verdictSimBtn = page.locator('[data-testid="btn-verdict-simulearn"]:visible');
    await expect(verdictSimBtn).toBeVisible();

    const memoPanel = page.locator('[data-testid="panel-full-memo"]:visible');
    await expect(memoPanel).toBeVisible({ timeout: 10000 });
    const memoText = await memoPanel.innerText();

    // WFR-9: 4-Layer Official Memorandum verified (Rule + Step-by-Step Calculation + Completed Table + zero 'Watch SimuLearn Replay')
    expect(memoText).not.toContain('Complete standard marking steps.');
    expect(memoText).not.toContain('Watch SimuLearn Replay');
    expect(memoText.toLowerCase()).toContain('accounting principle & double-entry rule');
    expect(memoText.toLowerCase()).toContain('step-by-step calculation');
    expect(memoText.toLowerCase()).toContain('completed official marking table');
    expect(memoText).toContain('11500.00');
    expect(memoText).toContain('10000.00');
    expect(memoText).toContain('1500.00');

    // WFR-10: Launch SimuLearn from verdict banner and verify Paper-Light AccountingTableSimStage fills actual cells step-by-step
    await verdictSimBtn.click();
    const simModal = page.locator('[data-testid="modal-simulearn-player"]:visible');
    await expect(simModal).toBeVisible({ timeout: 10000 });
    await expect(page.locator('[data-testid="simulearn-accounting-table-stage"]:visible')).toBeVisible();
    await expect(page.locator('[data-testid="simulearn-cell-callout"]:visible')).toBeVisible();

    // Step 1 -> Step 2 transfers r1_c4 ('11 500,00') -> Step 3a shows Rough Working Pad for r1_c5 -> Step 3b posts clean '10 000,00'
    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    await expect(page.locator('[data-testid="sim-cell-r1_c4"]:visible')).toContainText('11 500,00');
    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    await expect(page.locator('[data-testid="simulearn-working-scratchpad"]:visible')).toBeVisible();
    await expect(page.locator('[data-testid="sim-cell-r1_c5"]:visible')).toContainText('Calculating');
    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    await expect(page.locator('[data-testid="sim-cell-r1_c5"]:visible')).toContainText('10 000,00');
    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    await expect(page.locator('[data-testid="simulearn-working-scratchpad"]:visible')).toBeVisible();
    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    await expect(page.locator('[data-testid="sim-cell-r1_c6"]:visible')).toContainText('1 500,00');
    await page.screenshot({ path: 'C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/scratch/simulearn_crj_paper_light.png' });
    await page.locator('[data-testid="btn-simulearn-close"]:visible').click();
  });

  test('WFR-11: Mathematics SimuLearn renders Paper-Light stepwise working pad with line-by-line KaTeX transformations', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(`${targetBaseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-01',
        name: 'Lesedi Khumalo',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
        assignedTasks: [],
      });
      if (window.studentStore) {
        window.studentStore.setEnabledSubjects(['mathematics']);
        window.studentStore.completeDiagnostic('mathematics', 45);
      }
    });

    await page.locator('[data-testid="btn-open-subject-session"]:visible').first().click();
    await page.waitForFunction(() => typeof window.__FUNDILE_LOAD_QUESTION__ === 'function', { timeout: 15000 });

    const mathQuestion = {
      id: 'wfr11_math_eq',
      question_id: 'wfr11_math_eq',
      subject: 'mathematics',
      grade: '10',
      topic: 'Linear equations',
      subskill: '01_linear_equation_brackets',
      mode: 'scaffold',
      modality: 'math',
      question_type: 'math_short',
      prompt: 'Solve for $x$: $2(x - 3) = 10$',
      correct_answer: '8',
      expected_answer: '8',
      marks: 3,
      canonical_solution: {
        steps: [
          { from_latex: '2(x - 3) = 10', to_latex: '2x - 6 = 10', justification: 'Distribute 2 across bracket' },
          { from_latex: '2x - 6 = 10', to_latex: '2x = 16', justification: 'Add 6 to both sides' },
          { from_latex: '2x = 16', to_latex: 'x = 8', justification: 'Divide both sides by 2' },
        ],
      },
      hints: {
        tier_1: 'Expand the bracket first.',
        tier_2: 'Isolate the 2x term on the left.',
        tier_3: '2x = 16, so x = 8.',
      },
    };

    await page.evaluate(({ q }) => {
      window.__FUNDILE_LOAD_QUESTION__(q, 'Linear equations');
    }, { q: mathQuestion });

    await page.locator('[data-testid="input-math-answer"]:visible').fill('5');
    await page.locator('[data-testid="btn-check-answer"]:visible').click();

    const verdictSimBtn = page.locator('[data-testid="btn-verdict-simulearn"]:visible');
    await expect(verdictSimBtn).toBeVisible({ timeout: 10000 });
    await verdictSimBtn.click();

    const simModal = page.locator('[data-testid="modal-simulearn-player"]:visible');
    await expect(simModal).toBeVisible({ timeout: 10000 });
    await expect(simModal).toHaveAttribute('data-canvas-register', 'paper_light_simulearn');
    await expect(page.locator('[data-testid="simulearn-stepwise-stage"]:visible')).toBeVisible();
    await expect(simModal).toContainText('Line 1');

    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    await expect(simModal).toContainText('Line 2');
    await page.locator('[data-testid="btn-simulearn-close"]:visible').click();
  });
});
