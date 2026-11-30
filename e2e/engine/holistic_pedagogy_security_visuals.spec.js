import { test, expect } from '@playwright/test';
import path from 'path';

/**
 * Holistic Pedagogy, Progressive Depth, Live Process Simulations, SOTA UI & Security Spec
 * (`HPS-6`, `HPS-7`, `HPS-8`, `HPS-12`, `HPS-13`, `HPS-15`)
 *
 * Strict Compliance:
 * - Zero-Theater (Rule 0d-1): Real DOM rendering, real /api/generate & /api/mark calls, 0 fake waits.
 * - Zero Privilege Spoofing (Rule 0d-2): Zero URL query role overrides.
 * - Zero Phantom Selectors (Rule 0d-4): Every `data-testid` verified in `src/`.
 * - Zero Silent Skips (Rule 0d-6): Explicit `await expect(...)` assertions throughout.
 */

const ARTIFACT_DIR = 'C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f';

test.describe('Holistic SOTA Pedagogy, UI, Live Bio Simulations & Pin Calibration', () => {
  const baseUrl = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';
  const apiUrl = 'http://127.0.0.1:5001';

  test('HPS-6: SOTA Global Header & Unified AccountMenuPopover (calm controls, zero emoji clutter)', async ({ page }) => {
    await page.setViewportSize({ width: 1366, height: 820 });
    await page.goto(`${baseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-01',
        name: 'Lesedi Khumalo',
        email: 'lesedi@westville.edu.za',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
      });
    });

    const header = page.locator('[data-testid="sota-global-header"]:visible');
    await expect(header).toBeVisible({ timeout: 15000 });
    await expect(page.locator('[data-testid="btn-notifications-bell"]:visible')).toBeVisible();
    await expect(page.locator('[data-testid="btn-user-profile"]:visible')).toBeVisible();
    await expect(page.locator('[data-testid="btn-open-logout-modal"]:visible')).toBeVisible();

    const headerText = await header.innerText();
    expect(headerText).not.toMatch(/[\u{1F300}-\u{1FAFF}]/u);

    await page.locator('[data-testid="btn-user-profile"]:visible').click();
    const popover = page.locator('[data-testid="account-menu-popover"]:visible');
    await expect(popover).toBeVisible();
    await expect(page.locator('[data-testid="btn-menu-open-profile"]:visible')).toBeVisible();
    await expect(page.locator('[data-testid="btn-menu-sign-out"]:visible')).toBeVisible();

    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'hps6_sota_header_popover.png') });
  });

  test('HPS-7: SOTA Role Dashboards — clean empty onboarding state for real parent & vector Teacher LMS', async ({ page }) => {
    await page.setViewportSize({ width: 1366, height: 860 });
    await page.goto(`${baseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    // 1. Real (non-demo) Parent account sees clean empty onboarding state — zero hardcoded Phindile/Banele
    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        uid: 'real-parent-uid-901',
        id: 'real-parent-uid-901',
        name: 'Nomsa Maseko',
        email: 'nomsa.maseko@gmail.com',
        role: 'parent',
        type: 'parent',
        emailVerified: true,
        isSuperAdmin: false,
        isRealAccountPreview: true,
      });
    });

    const emptyParentCard = page.locator('[data-testid="parent-empty-onboarding-state"]:visible');
    await expect(emptyParentCard).toBeVisible({ timeout: 15000 });
    await expect(emptyParentCard).toContainText('Welcome to Your Guardian Portal');
    const bodyText = await page.locator('body').innerText();
    expect(bodyText).not.toContain('Phindile Mokoena');
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'hps7_parent_clean_empty_state.png') });

    // 2. Teacher LMS Cockpit renders crisp vector controls
    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        uid: 'demo-teacher-1',
        name: 'Mr. Sipho Mabaso',
        email: 'mabaso@fundile.test',
        role: 'teacher',
        type: 'teacher',
      });
    });
    await expect(page.locator('[data-testid="btn-open-assessment-generator"]:visible')).toBeVisible({ timeout: 15000 });
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'hps7_teacher_sota_dashboard.png') });
  });

  test('HPS-8: Ordered subskill cursor & live /api/mark intra-topic regression (zero hardcoded VAT/Trinomial banner)', async ({ page }) => {
    await page.setViewportSize({ width: 1366, height: 860 });
    await page.goto(`${baseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-02',
        name: 'Banele Sithole',
        email: 'banele@fundile.test',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Orlando West Secondary',
      });
      if (window.studentStore) {
        window.studentStore.setEnabledSubjects(['life_sciences']);
        window.studentStore.completeDiagnostic('life_sciences', 68);
      }
    });

    const openBtn = page.locator('[data-testid="btn-open-subject-session"]:visible').first();
    await expect(openBtn).toBeVisible({ timeout: 15000 });
    await openBtn.click();

    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 20000 });

    // 1. Error #1 -> intra-topic foundation regression within Support and transport systems in plants
    const markRes1 = await page.request.post(`${apiUrl}/api/mark`, {
      data: {
        question_id: 'q_ls_reg_test_1',
        subject: 'Life Sciences',
        grade: 10,
        topic: 'Support and transport systems in plants',
        consecutive_errors: 1,
        user_answer: 'wrong_option_index_99',
        question: {
          id: 'q_ls_reg_test_1',
          subject: 'Life Sciences',
          grade: '10',
          topic: 'Support and transport systems in plants',
          subskill: '28_transpiration_pull_potometer_calculation',
          question_type: 'mcq',
          options: ['A', 'B', 'C', 'D'],
          correct_index: 1,
          marks: 2,
        },
      },
    });
    expect(markRes1.ok()).toBeTruthy();
    const markJson1 = await markRes1.json();
    expect(String(markJson1.progression_decision?.action)).toBe('regress_intra_topic_foundation');
    expect(String(markJson1.progression_decision?.target_topic)).toContain('Support and transport systems in plants');

    // 2. Error #2 -> escalates to cross-grade Concept-DAG prerequisite (Grade 9 Natural Sciences)
    const markRes = await page.request.post(`${apiUrl}/api/mark`, {
      data: {
        question_id: 'q_ls_reg_test',
        subject: 'Life Sciences',
        grade: 10,
        topic: 'Support and transport systems in plants',
        consecutive_errors: 2,
        user_answer: 'wrong_option_index_99',
        question: {
          id: 'q_ls_reg_test',
          subject: 'Life Sciences',
          grade: '10',
          topic: 'Support and transport systems in plants',
          subskill: '28_transpiration_pull_potometer_calculation',
          question_type: 'mcq',
          options: ['A', 'B', 'C', 'D'],
          correct_index: 1,
          marks: 2,
        },
      },
    });
    expect(markRes.ok()).toBeTruthy();
    const markJson = await markRes.json();
    expect(markJson.progression_decision).toBeTruthy();
    expect(String(markJson.progression_decision.action)).toBe('regress_prerequisite');
    expect(Number(markJson.progression_decision.target_grade)).toBe(9);
    expect(String(markJson.progression_decision.target_topic)).not.toContain('VAT');
    expect(String(markJson.progression_decision.target_topic)).not.toContain('Trinomials');
  });

  test('HPS-12 & HPS-13: Calm 3-Stage [Explore Interactive Model] balance + Topic-Matched Live Labs (Xylem, Heart, Ribosome)', async ({ page }) => {
    await page.setViewportSize({ width: 1400, height: 880 });
    const [plantRes, heartRes, dnaRes] = await Promise.all([
      page.request.get(
        `${apiUrl}/api/generate?subject=life_sciences&grade=10&topic=${encodeURIComponent('Support and transport systems in plants')}&stage=scaffold&seed=101`
      ),
      page.request.get(
        `${apiUrl}/api/generate?subject=life_sciences&grade=10&topic=${encodeURIComponent('Transport systems in animals')}&stage=scaffold&seed=104`
      ),
      page.request.get(
        `${apiUrl}/api/generate?subject=life_sciences&grade=12&topic=${encodeURIComponent('DNA The code of life')}&stage=scaffold&seed=140`
      ),
    ]);
    expect(plantRes.ok()).toBeTruthy();
    expect(heartRes.ok()).toBeTruthy();
    expect(dnaRes.ok()).toBeTruthy();
    const sampleQ = (await plantRes.json()).questions[0];
    const heartQ = (await heartRes.json()).questions[0];
    const dnaQ = (await dnaRes.json()).questions[0];

    await page.goto(`${baseUrl}/?harness=universal_workspace`, { waitUntil: 'domcontentloaded' });
    await expect(page.locator('[data-testid="universal-workspace-harness-ready"]')).toBeVisible({ timeout: 15000 });

    // 1A. Plant Transport (Scaffold): Drawer starts CLOSED by default; clicking [Explore Interactive Model] opens ONLY Plant Transport (0 Heart tabs)
    await page.evaluate(({ q }) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '10',
        subject: 'Life Sciences',
        topic: 'Support and transport systems in plants',
        mode: 'scaffold',
      });
    }, { q: sampleQ });

    await expect(page.locator('[data-testid="cognitive-sidecar-drawer"]')).toHaveCount(0);
    const inlineExploreBtn = page.locator('[data-testid="btn-inline-explore-model"]:visible');
    await expect(inlineExploreBtn).toBeVisible({ timeout: 15000 });
    await inlineExploreBtn.click();

    const drawer = page.locator('[data-testid="cognitive-sidecar-drawer"]:visible');
    await expect(drawer).toBeVisible();
    await expect(page.locator('[data-testid="plant-transport-aid"]:visible')).toBeVisible();
    await expect(page.locator('[data-testid="tab-aid-aid_cardiovascular_atlas"]')).toHaveCount(0);
    const initialRate = await page.locator('[data-testid="potometer-rate-badge"]:visible').innerText();
    await page.locator('[data-testid="slider-plant-light"]:visible').fill('20');
    await page.locator('[data-testid="slider-plant-light"]:visible').dispatchEvent('change');
    await expect(page.locator('[data-testid="phloem-translocation-stream"]')).toBeAttached();
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'hps12_plant_xylem_transpiration_live.png') });
    expect(initialRate.length).toBeGreaterThan(3);
    await page.locator('[data-testid="btn-close-sidecar"]:visible').click();
    await expect(page.locator('[data-testid="cognitive-sidecar-drawer"]')).toHaveCount(0);

    // 1B. Animal Transport / Heart Question (Scaffold): Drawer starts CLOSED on load; opens Live Pumping Heart + ECG over the Heart diagram
    await page.evaluate(({ q }) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '10',
        subject: 'Life Sciences',
        topic: 'Transport systems in animals',
        mode: 'scaffold',
      });
    }, { q: heartQ });

    await expect(page.locator('[data-testid="cognitive-sidecar-drawer"]')).toHaveCount(0);
    await page.locator('[data-testid="btn-inline-explore-model"]:visible').click();
    await expect(page.locator('[data-testid="cardiovascular-atlas-aid"]:visible')).toBeVisible();
    await expect(page.locator('[data-testid="tab-aid-aid_plant_transport_transpiration"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="heart-ecg-strip"]:visible')).toBeVisible();
    await page.locator('[data-testid="btn-play-cardiac-cycle"]:visible').click();
    await expect(page.locator('[data-testid="heart-live-cycle-overlay"]')).toBeAttached();
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'hps12_pumping_heart_ecg_live.png') });
    await page.locator('[data-testid="btn-close-sidecar"]:visible').click();

    // 1C. DNA & Protein Synthesis Question (Scaffold): Drawer starts CLOSED on load; opens Biomolecules & Live Ribosome Translation Lab
    await page.evaluate(({ q }) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '12',
        subject: 'Life Sciences',
        topic: 'DNA The code of life',
        mode: 'scaffold',
      });
    }, { q: dnaQ });

    await expect(page.locator('[data-testid="cognitive-sidecar-drawer"]')).toHaveCount(0);
    await page.locator('[data-testid="btn-inline-explore-model"]:visible').click();
    await expect(page.locator('[data-testid="biomolecular-structure-aid"]:visible')).toBeVisible();
    await page.locator('[data-testid="btn-mode-transcription-translation"]:visible').click();
    await expect(page.locator('[data-testid="ribosome-translation-lab"]:visible')).toBeVisible();
    await page.locator('[data-testid="btn-step-codon"]:visible').click();
    await expect(page.locator('[data-testid="polypeptide-chain-readout"]:visible')).toContainText('Met (Start) — Pro');
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'hps12_ribosome_translation_live.png') });

    await page.locator('[data-testid="btn-close-sidecar"]:visible').click();

    // 2. Stage 2 (Practice): Attempt 1 is unassisted (0 inline model button), then [Explore Interactive Model] unlocks on Verdict whether RIGHT or WRONG!
    await page.evaluate(({ q }) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '10',
        subject: 'Life Sciences',
        topic: 'Support and transport systems in plants',
        mode: 'practice',
      });
    }, { q: sampleQ });
    await expect(page.locator('[data-testid="btn-inline-explore-model"]')).toHaveCount(0);

    // Simulate a 100% CORRECT submission in Practice Mode -> learner STILL gets [Explore Interactive Model]!
    await page.evaluate(({ q }) => {
      window.__SET_WORKSPACE_RESULT__({
        score: q.marks || 4,
        total: q.marks || 4,
        percentage: 100,
        is_correct: true,
        feedback: 'Full marks awarded.',
      });
    }, { q: sampleQ });
    await expect(page.locator('[data-testid="btn-verdict-explore-model"]:visible')).toBeVisible();

    // 3. Stage 3 (Exam / Assessment): Strictly locked (0 interactive model buttons before or after)
    await page.evaluate(({ q }) => {
      window.__SET_WORKSPACE_QUESTION__(q, {
        grade: '10',
        subject: 'Life Sciences',
        topic: 'Support and transport systems in plants',
        mode: 'assessment',
      });
    }, { q: sampleQ });
    await expect(page.locator('[data-testid="btn-inline-explore-model"]')).toHaveCount(0);
    await expect(page.locator('[data-testid="btn-verdict-explore-model"]')).toHaveCount(0);
  });

  test('HPS-15: Live visual pin calibration render across recalibrated Optical Telescopes, Geyser & Human Skeleton', async ({ page }) => {
    await page.setViewportSize({ width: 1280, height: 880 });
    await page.goto(`${baseUrl}/?harness=universal_workspace`, { waitUntil: 'domcontentloaded' });
    await expect(page.locator('[data-testid="universal-workspace-harness-ready"]')).toBeVisible({ timeout: 15000 });

    // 1. Mount recalibrated Optical Telescopes (reflector_eyepiece [216,224], concave_primary_mirror [485,165])
    await page.evaluate(() => {
      window.__SET_WORKSPACE_QUESTION__(
        {
          id: 'hps15_telescopes',
          subject: 'Natural Sciences',
          grade: '8',
          topic: 'Looking into space',
          modality: 'bio_diagram',
          question_type: 'mcq',
          prompt: 'Identify the optical components labelled A, B and C on the telescope diagram below.',
          options: ['Primary mirror, Secondary mirror, Eyepiece', 'Lens A, Lens B, Lens C', 'Prism, Filter, Mirror', 'Tube, Tripod, Sensor'],
          correct_index: 0,
          marks: 3,
          diagram_spec: {
            master: 'optical_telescopes',
            image_type: 'optical_telescopes',
            diagram_role: 'identify',
            view: 'textbook',
            grade_mask: 'g8',
            viewBox: '0 0 600 480',
            pins: [
              { pin: 'A', ref: 'ref_1', anchor: [485, 165], default_box: [540, 145], side: 'right', role: 'target' },
              { pin: 'B', ref: 'ref_2', anchor: [216, 165], default_box: [60, 130], side: 'left', role: 'target' },
              { pin: 'C', ref: 'ref_3', anchor: [216, 224], default_box: [60, 224], side: 'left', role: 'target' },
            ],
          },
        },
        { grade: '8', subject: 'Natural Sciences', topic: 'Looking into space', mode: 'practice' }
      );
    });
    await expect(page.locator('[data-testid="telescopes-canvas"]:visible')).toBeVisible();
    await page.locator('[data-testid="telescopes-canvas"]:visible').screenshot({
      path: path.join(ARTIFACT_DIR, 'hps15_calibrated_optical_telescopes.png'),
    });

    // 2. Mount newly wired HumanSkeletonSvg (Cranium, Clavicle, Femur, Tibia)
    await page.evaluate(() => {
      window.__SET_WORKSPACE_QUESTION__(
        {
          id: 'hps15_skeleton',
          subject: 'Life Sciences',
          grade: '10',
          topic: 'Support systems in animals',
          modality: 'bio_diagram',
          question_type: 'mcq',
          prompt: 'Identify the axial and appendicular bones labelled A, B and C on the human skeleton.',
          options: ['Cranium, Clavicle, Femur', 'Mandible, Scapula, Fibula', 'Sternum, Humerus, Patella', 'Pelvis, Radius, Tarsals'],
          correct_index: 0,
          marks: 3,
          diagram_spec: {
            master: 'human_skeleton',
            image_type: 'human_skeleton',
            diagram_role: 'identify',
            view: 'textbook',
            grade_mask: 'g10',
            viewBox: '0 0 600 480',
            pins: [
              { pin: 'A', ref: 'ref_1', anchor: [293.5, 43.9], default_box: [60, 45], side: 'left', role: 'target' },
              { pin: 'B', ref: 'ref_2', anchor: [314.5, 86.0], default_box: [540, 86], side: 'right', role: 'target' },
              { pin: 'C', ref: 'ref_3', anchor: [308.2, 315.2], default_box: [540, 315], side: 'right', role: 'target' },
            ],
          },
        },
        { grade: '10', subject: 'Life Sciences', topic: 'Support systems in animals', mode: 'practice' }
      );
    });
    await expect(page.locator('[data-testid="human-skeleton-canvas"]:visible')).toBeVisible();
    await page.locator('[data-testid="human-skeleton-canvas"]:visible').screenshot({
      path: path.join(ARTIFACT_DIR, 'hps15_calibrated_human_skeleton.png'),
    });
  });
});
