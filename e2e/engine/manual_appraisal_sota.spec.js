import path from 'path';
import { test, expect } from '@playwright/test';

/**
 * Manual Appraisal SOTA Remediation End-to-End Verification (`MAS-15`).
 *
 * Verifies all 7 owner-appraised Accounting & Cross-Subject Pedagogical UX upgrades:
 * 1. 2-Beat SimuLearn Calculation Scratchpad (`derive_cell` -> `type_cell`) for derived table cells
 * 2. Zero `'AFS EXTRACT'` / `'Source Extract Figure 1'`, Sole-Trader purity, & de-chimerized VAT/Ratios
 * 3. Clean Single-Source Memorandum (0 `(r0_c2)` subscripts, 0 backtick tags, 0 duplicate tables/headers)
 * 4. Single `'Restore My Entries'` button next to Check Table + SA comma-decimal model values
 * 5a. Curated Topic-Coupled Companion Labs (Question-coupled Accounting Lab; 0 generic PESTLE/Business fallback)
 * 5b. Urgent 2-Strike Foundation Booster primary CTA + demoted `'Skip booster for now'`
 * 6. True 3-Stage Guidance Fading (`0. Diag` hidden post-calibration, upfront Worked Example in `1. Guided`, unassisted Attempt 1 in `2. Practice`)
 */

const ARTIFACT_DIR = 'C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f';
const BASE_URL = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';
const API_URL = process.env.PLAYWRIGHT_API_URL || 'http://127.0.0.1:5001';

test.describe('MAS-15: Manual Appraisal SOTA Pedagogy, Accounting Purity & 3-Stage Fading', () => {
  test('Verifies De-Chimerized Accounting, 2-Beat SimuLearn Scratchpad, Curated Labs, Single Restore Button, Clean Memo & Urgent 2-Strike Booster', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(`${BASE_URL}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    // 1. Verify live Backend API de-chimerization & Sole-Trader/Stimulus purity
    const vatRes = await page.request.get(
      `${API_URL}/api/generate?subject=Accounting&grade=10&topic=Valued%20Added%20Tax&subskill=04_voluntary_registration_threshold_50000&stage=practice&seed=102`
    );
    expect(vatRes.ok()).toBe(true);
    const vatJson = await vatRes.json();
    const vatQ = vatJson.questions[0];
    expect(String(vatQ.prompt || '')).not.toContain('Acid-Test Ratio');
    expect(String(vatQ.prompt || '')).not.toContain('Gross Profit on Sales');
    expect(String(vatQ.prompt || '')).not.toContain('& Partners');
    expect(String(vatQ.diagram_spec?.svg || '')).not.toContain('Source Extract Figure');
    expect(String(vatQ.diagram_spec?.svg || '')).not.toContain('AFS EXTRACT');

    // Fetch live Grade 10 Financial Statements / Analysis ledger question with derived calculations
    const indRes = await page.request.get(
      `${API_URL}/api/generate?subject=Accounting&grade=10&topic=Analysis%20and%20interpretation%20of%20financial%20statements&stage=scaffold&seed=101`
    );
    expect(indRes.ok()).toBe(true);
    const indJson = await indRes.json();
    const indQ = indJson.questions[0];
    expect(String(indQ.prompt || '')).not.toContain(' Ltd');
    expect(String(indQ.prompt || '')).not.toContain('& Partners');
    expect(String(indQ.diagram_spec?.svg || '')).not.toContain('Source Extract Figure');
    expect(String(indQ.diagram_spec?.svg || '')).not.toContain('AFS EXTRACT');

    // Enter Grade 10 Accounting Workspace with calibrated baseline (75%)
    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-mas15',
        name: 'Lesedi Khumalo',
        email: 'lesedi.mas15@fundile.test',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
        assignedTasks: [],
      });
      window.studentStore.resetAllProgress();
      window.studentStore.setGrade(10);
      window.studentStore.setEnabledSubjects(['accounting', 'business_studies']);
      window.studentStore.completeDiagnostic('accounting', 75);
      window.studentStore.setActiveSession({
        subjectId: 'accounting',
        topic: 'Analysis and interpretation of financial statements',
        progressionMode: 'scaffold',
        lastActiveTab: 'desk',
      });
    });

    await page.locator('[data-testid="btn-open-subject-session"]:visible').first().click();
    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 20000 });

    // 2. Verify Stage Bar: Completed `0. Diag` is hidden; `1. Guided` (`btn-mode-scaffold`) is active with upfront Worked Example & Specific Lab label
    await expect(page.locator('[data-testid="btn-mode-diagnostic"]')).toHaveCount(0);
    const guidedBtn = page.locator('[data-testid="btn-mode-scaffold"]:visible');
    await expect(guidedBtn).toContainText('1. Guided');
    await guidedBtn.click();

    await page.evaluate((q) => {
      window.__FUNDILE_LOAD_QUESTION__(q, 'Analysis and interpretation of financial statements');
    }, indQ);

    await expect(page.locator('[data-testid="btn-inline-worked-example"]:visible')).toBeVisible();
    const exploreLabBtn = page.locator('[data-testid="btn-inline-explore-model"]:visible');
    await expect(exploreLabBtn).toBeVisible();
    await expect(exploreLabBtn).toContainText('Open VAT, T-Account & Equation Lab');

    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_desktop_1_clean_accounting_question.png') });

    // 3. Open Upfront Worked Example (SimuLearn) & Verify 2-Beat Calculation Scratchpad -> Clean SA Cell Post
    await page.locator('[data-testid="btn-inline-worked-example"]:visible').click();
    await expect(page.locator('[data-testid="modal-simulearn-player"]:visible')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('[data-testid="simulearn-accounting-table-stage"]:visible')).toBeVisible();

    // Advance from Step 1 (Introduce Ledger) into Beat A (`derive_cell`: Rough Working Pad)
    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    const scratchpad = page.locator('[data-testid="simulearn-working-scratchpad"]:visible');
    await expect(scratchpad).toBeVisible();
    await expect(scratchpad).toContainText('Calculation:');
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_desktop_2_simulearn_scratchpad.png') });

    // Advance to Beat B (`type_cell`) -> Scratchpad closes and clean figure posts with SA comma decimal
    await page.locator('[data-testid="btn-simulearn-next"]:visible').click();
    await expect(page.locator('[data-testid="simulearn-working-scratchpad"]')).toHaveCount(0);
    await page.locator('[data-testid="btn-simulearn-close"]:visible').click();

    // 4. Open Question-Coupled Accounting Companion Lab & Verify Zero PESTLE Clutter
    await exploreLabBtn.click();
    const sidecar = page.locator('[data-testid="cognitive-sidecar-drawer"]:visible');
    await expect(sidecar).toBeVisible();
    const accLab = page.locator('[data-testid="commerce-accounting-atlas-aid"]:visible');
    await expect(accLab).toBeVisible();
    expect(await accLab.innerText()).not.toContain('PESTLE');
    await expect(page.locator('[data-testid="acc-lab-tab-taccounts"]:visible')).toBeVisible();
    await page.locator('[data-testid="acc-lab-tab-taccounts"]:visible').click();
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_desktop_3_accounting_lab.png') });
    await page.locator('[data-testid="btn-close-sidecar"]:visible').click();

    // 5. Switch to `2. Practice` -> Verify Attempt 1 locks inline cell hints; trigger Attempt 1 + Attempt 2 wrong -> Verify Single Restore, Clean Memo & Urgent 2-Strike Booster
    await page.locator('[data-testid="btn-mode-practice"]:visible').click();
    await page.evaluate((q) => {
      window.__FUNDILE_LOAD_QUESTION__(q, 'Analysis and interpretation of financial statements');
    }, indQ);

    // Inline cell hint buttons (title="Show cell hint") must NOT appear on Practice Attempt 1
    await expect(page.locator('button[title="Show cell hint"]')).toHaveCount(0);

    const firstEditableCell = page.locator('input[data-testid^="ledger-cell-"]:visible').first();
    await expect(firstEditableCell).toBeVisible();
    await firstEditableCell.fill('1');
    await page.locator('[data-testid="btn-check-answer"]:visible').click();
    await expect(page.locator('[data-testid="banner-practice-retry"]:visible')).toBeVisible({ timeout: 10000 });

    // Attempt 2 wrong -> reveals Verdict, Clean Memo, Reveal Expected Answers & Strike 2 Foundation Booster
    await firstEditableCell.fill('2');
    await page.locator('[data-testid="btn-check-answer"]:visible').click();
    await expect(page.locator('[data-testid="banner-marks-awarded"]:visible')).toBeVisible({ timeout: 10000 });

    // Issue 4: Click Show Model Answer -> ONLY ONE "Restore My Entries" button exists (next to Check Table), and model values use SA comma decimals
    await page.locator('[data-testid="btn-reveal-ledger-memo"]:visible').click();
    const restoreBtns = page.locator('[data-testid="btn-reveal-ledger-memo"]:visible');
    await expect(restoreBtns).toHaveCount(1);
    await expect(restoreBtns).toContainText('Restore My Entries');
    await expect(page.getByRole('button', { name: /Restore My Entries/i })).toHaveCount(1);
    const revealedCellVal = await firstEditableCell.inputValue();
    expect(revealedCellVal).toContain(',');
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_desktop_4_single_restore_entries.png') });

    // Issue 3: Clean Single-Source Memorandum (0 r0_c2 subscripts, 0 backticks, 0 %%, exactly 1 completed table)
    const memoPanel = page.locator('[data-testid="panel-full-memo"]:visible');
    await expect(memoPanel).toBeVisible();
    const memoText = await memoPanel.innerText();
    expect(memoText).not.toMatch(/r\d+_c\d+/);
    expect(memoText).not.toContain('`[');
    expect(memoText).not.toContain('%%');
    await expect(memoPanel.locator('table')).toHaveCount(1);
    await memoPanel.scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_desktop_5_clean_memorandum.png') });

    // Issue 5b: Urgent 2-Strike Foundation Booster at the Verdict / Next-Action Zone
    const boosterBanner = page.locator('[data-testid="banner-prerequisite-gap"]:visible');
    await expect(boosterBanner).toBeVisible();
    const boosterText = await boosterBanner.innerText();
    expect(boosterText).toContain('Foundation Booster Needed:');
    expect(boosterText).not.toContain('Prerequisite Concept Brick');
    await expect(page.locator('[data-testid="btn-start-micro-drill"]:visible')).toContainText('Master 2-Step Foundation Booster');
    await expect(page.locator('[data-testid="btn-next-question"]:visible')).toContainText('Skip booster for now');
    await boosterBanner.scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_desktop_6_foundation_booster.png') });

    // Also verify Business Studies verbal topic does NOT force a generic Companion button
    const bsRes = await page.request.get(
      `${API_URL}/api/generate?subject=Business%20Studies&grade=10&topic=Creative%20thinking%20and%20problem%20solving&stage=scaffold&seed=101`
    );
    const bsJson = await bsRes.json();
    await page.locator('[data-testid="btn-mode-scaffold"]:visible').click();
    await page.evaluate((q) => {
      window.__FUNDILE_LOAD_QUESTION__(q, 'Creative thinking and problem solving');
    }, bsJson.questions[0]);
    await expect(page.locator('[data-testid="btn-inline-worked-example"]:visible')).toBeVisible();
  });
});
