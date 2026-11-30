import { test, expect } from '@playwright/test';
import path from 'path';

/**
 * Concept-DAG v2.0, Grade-Handoff Entry Frontier & Closed-Loop Archetype Regression E2E Spec
 * (CDG-15: Verifies Grade G-1 -> G Handoff Entry, Archetype-Specific Brick Decomposition,
 * Expected-Grade Badges, Quantitative Maths Tool Bridges, and 2-Win Automatic Climb-Back-Up).
 *
 * Strict Zero-Theater Compliance (Rules 0d-1..0d-9):
 * - Real DOM interactions, real /api/curriculum/topic-frontier, /api/generate, and /api/mark calls.
 * - Zero silent skips, zero hardcoded delays, zero phantom selectors.
 */

const ARTIFACT_DIR = 'C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f';

async function submitMathAnswerInWorkspace(page, answerText) {
  const inputSingle = page.locator('[data-testid="input-math-answer"]:visible');
  await expect(inputSingle).toBeVisible({ timeout: 15000 });
  await inputSingle.fill(String(answerText));
  const checkBtn = page.locator('[data-testid="btn-check-answer"]:visible');
  await expect(checkBtn).toBeEnabled({ timeout: 10000 });
  await checkBtn.click();
}

test.describe('Concept-DAG v2.0: Grade-Handoff Frontier, Brick Decomposition & 2-Win Climb-Back-Up', () => {
  const baseUrl = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';
  const apiUrl = 'http://127.0.0.1:5001';

  test('CDG-5 & CDG-11: Diagnostic <60% starts at 01 Prior-Grade Bridge while >=60% starts directly at Grade 11 Handoff Frontier', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(`${baseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    // 1. Low Diagnostic (<60% -> 1. Scaffold) starts at index 0 (Prior-Grade Revision Bridge: 01_quadratic_factorisation_monic_integers)
    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr11-low',
        name: 'Sipho Dlamini',
        email: 'sipho.gr11@fundile.test',
        role: 'student',
        type: 'student',
        grade: 11,
        school: 'Westville High School',
      });
      window.studentStore.resetAllProgress();
      window.studentStore.setGrade(11);
      window.studentStore.setEnabledSubjects(['mathematics']);
      window.studentStore.completeDiagnostic('mathematics', 35);
      window.studentStore.setActiveSession({
        subjectId: 'mathematics',
        topic: 'Equations and inequalities',
        progressionMode: 'scaffold',
        lastActiveTab: 'desk',
      });
    });

    const openBtn = page.locator('[data-testid="btn-open-subject-session"]:visible').first();
    await expect(openBtn).toBeVisible({ timeout: 15000 });
    await openBtn.click();

    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 20000 });
    await page.waitForFunction(
      () => Boolean(window.__FUNDILE_ACTIVE_QUESTION__?.subskill),
      { timeout: 15000 }
    );
    const lowDiagSubskill = await page.evaluate(() => window.__FUNDILE_ACTIVE_QUESTION__?.subskill);
    expect(lowDiagSubskill).toBe('01_quadratic_factorisation_monic_integers');

    // 2. High Diagnostic (>=60% -> 2. Practice) skips Grade 10 monic revision and starts at Grade 11 Handoff Frontier
    await page.evaluate(() => {
      window.studentStore.resetAllProgress();
      window.studentStore.setGrade(11);
      window.studentStore.setEnabledSubjects(['mathematics']);
      window.studentStore.completeDiagnostic('mathematics', 72);
      window.studentStore.setActiveSession({
        subjectId: 'mathematics',
        topic: 'Equations and inequalities',
        progressionMode: 'practice',
        lastActiveTab: 'mathematics',
      });
    });

    await page.locator('[data-testid="tab-desk"]:visible').first().click();
    const openBtn2 = page.locator('[data-testid="btn-open-subject-session"]:visible').first();
    await expect(openBtn2).toBeVisible({ timeout: 15000 });
    await openBtn2.click();

    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 20000 });
    await page.waitForFunction(
      () =>
        Boolean(window.__FUNDILE_ACTIVE_QUESTION__?.subskill) &&
        window.__FUNDILE_ACTIVE_QUESTION__.subskill !== '01_quadratic_factorisation_monic_integers',
      { timeout: 15000 }
    );
    const highDiagSubskill = await page.evaluate(() => window.__FUNDILE_ACTIVE_QUESTION__?.subskill);
    expect(highDiagSubskill).toBe('12_completing_the_square_identify_term_to_add');
  });

  test('CDG-6 & CDG-14: Distinct Exam Archetypes decompose to distinct bricks + Physical Sciences surfaces Expected Grade & Maths Tool Bridge', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });

    // 1. Verify two distinct Grade 11 exam archetypes resolve to distinct Grade 10 prerequisite bricks via /api/mark
    const [resIneq, resRate] = await Promise.all([
      page.request.post(`${apiUrl}/api/mark`, {
        data: {
          question_id: 'q_ineq_35',
          subject: 'Mathematics',
          grade: '11',
          topic: 'Equations and inequalities',
          subskill: '35_quadratic_inequality_negative_leading_coef',
          consecutive_errors: 2,
          user_answer: 'wrong_999',
          question: {
            id: 'q_ineq_35',
            marks: 4,
            question_type: 'typed',
            correct_answer: 'x < -2 or x > 3',
            subskill: '35_quadratic_inequality_negative_leading_coef',
            misconception_tags: ['inequality_sign_flip'],
          },
        },
      }),
      page.request.post(`${apiUrl}/api/mark`, {
        data: {
          question_id: 'q_rate_49',
          subject: 'Mathematics',
          grade: '11',
          topic: 'Equations and inequalities',
          subskill: '49_word_problem_speed_distance_time',
          consecutive_errors: 2,
          user_answer: 'wrong_999',
          question: {
            id: 'q_rate_49',
            marks: 5,
            question_type: 'typed',
            correct_answer: '60',
            subskill: '49_word_problem_speed_distance_time',
            misconception_tags: ['rational_lcd_error'],
          },
        },
      }),
    ]);
    const jIneq = await resIneq.json();
    const jRate = await resRate.json();
    expect(jIneq.progression_decision?.expected_grade).toBe('10');
    expect(jRate.progression_decision?.expected_grade).toBe('10');
    expect(jIneq.progression_decision?.target_subskill).not.toBe(jRate.progression_decision?.target_subskill);

    // 2. Mount Grade 11 Physical Sciences (Vectors in two dimensions) and verify live Expected Grade badge + Maths Bridge chip
    await page.goto(`${baseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr11-phys',
        name: 'Thandiwe Nkosi',
        email: 'thandiwe.gr11@fundile.test',
        role: 'student',
        type: 'student',
        grade: 11,
        school: 'Westville High School',
      });
      window.studentStore.resetAllProgress();
      window.studentStore.setGrade(11);
      window.studentStore.setEnabledSubjects(['physical_sciences', 'mathematics']);
      window.studentStore.completeDiagnostic('physical_sciences', 70);
      window.studentStore.setActiveSession({
        subjectId: 'physical_sciences',
        topic: 'Vectors in two dimensions',
        progressionMode: 'practice',
        lastActiveTab: 'desk',
      });
    });

    const openBtn = page.locator('[data-testid="btn-open-subject-session"]:visible').first();
    await expect(openBtn).toBeVisible({ timeout: 15000 });
    await openBtn.click();
    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 20000 });

    // Load a deterministic single-input Physics Vectors question via live /api/generate so we can submit 2 wrong attempts cleanly
    const genRes = await page.request.get(
      `${apiUrl}/api/generate?subject=Physical%20Sciences&grade=11&topic=Vectors%20in%20two%20dimensions&stage=practice&seed=101`
    );
    const genData = await genRes.json();
    const physQ = genData.questions[0];
    await page.evaluate((q) => {
      window.__FUNDILE_LOAD_QUESTION__({
        ...q,
        question_type: 'typed',
        modality: 'math',
        sub_parts: undefined,
        parts: undefined,
        options: undefined,
        options_latex: undefined,
        prompt: 'Calculate the horizontal force component Fx (in N) for a 50 N force acting at 30° above the horizontal.',
        correct_answer: '43,30',
        marks: 3,
      }, 'Vectors in two dimensions');
    }, physQ);

    // Attempt 1 wrong (triggers Practice Guided Retry) -> Attempt 2 wrong (triggers Strike 2 Prerequisite Brick + Maths Bridge)
    await submitMathAnswerInWorkspace(page, '-99999');
    await expect(page.locator('[data-testid="banner-practice-retry"]:visible')).toBeVisible({ timeout: 15000 });
    await submitMathAnswerInWorkspace(page, '-88888');

    const gapBanner = page.locator('[data-testid="banner-prerequisite-gap"]:visible');
    await expect(gapBanner).toBeVisible({ timeout: 15000 });
    const expBadge = page.locator('[data-testid="badge-expected-grade"]:visible');
    await expect(expBadge).toBeVisible();
    await expect(expBadge).toContainText('Expected in Grade 10');

    const mathBridgeBtn = page.locator('[data-testid="btn-start-math-bridge-drill"]:visible');
    await expect(mathBridgeBtn).toBeVisible();
    await expect(mathBridgeBtn).toContainText('Practice Grade 10 Maths Skill');

    await gapBanner.scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'cdg15_physics_math_bridge_banner.png') });
  });

  test('CDG-12..14: Closed-Loop Descent to Grade 10 Brick & Automatic 2-Win Climb-Back-Up to Fresh Seed of Grade 11 Archetype', async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.goto(`${baseUrl}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr11-climb',
        name: 'Kagiso Mokoena',
        email: 'kagiso.gr11@fundile.test',
        role: 'student',
        type: 'student',
        grade: 11,
        school: 'Westville High School',
      });
      window.studentStore.resetAllProgress();
      window.studentStore.setGrade(11);
      window.studentStore.setEnabledSubjects(['mathematics']);
      window.studentStore.completeDiagnostic('mathematics', 72);
      window.studentStore.setActiveSession({
        subjectId: 'mathematics',
        topic: 'Equations and inequalities',
        progressionMode: 'practice',
        lastActiveTab: 'desk',
      });
    });

    const openBtn = page.locator('[data-testid="btn-open-subject-session"]:visible').first();
    await expect(openBtn).toBeVisible({ timeout: 15000 });
    await openBtn.click();
    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 20000 });

    // Fetch real Grade 11 Exam Archetype 49 (speed-distance-time) with seed 101
    const parentRes = await page.request.get(
      `${apiUrl}/api/generate?subject=Mathematics&grade=11&topic=Equations%20and%20inequalities&subskill=49_word_problem_speed_distance_time&stage=practice&seed=101`
    );
    const parentData = await parentRes.json();
    const parentQ = parentData.questions[0];
    expect(parentQ.subskill).toBe('49_word_problem_speed_distance_time');

    await page.evaluate((q) => {
      window.__FUNDILE_LOAD_QUESTION__(q, 'Equations and inequalities');
    }, parentQ);

    // Submit 2 wrong answers in Practice mode to trigger Strike 2 Grade 10 Prerequisite Brick
    await submitMathAnswerInWorkspace(page, '-99991');
    await expect(page.locator('[data-testid="banner-practice-retry"]:visible')).toBeVisible({ timeout: 15000 });
    await submitMathAnswerInWorkspace(page, '-99992');

    await expect(page.locator('[data-testid="banner-prerequisite-gap"]:visible')).toBeVisible({ timeout: 15000 });
    await expect(page.locator('[data-testid="badge-expected-grade"]:visible')).toContainText('Expected in Grade 10');

    // Step down into the Grade 10 Prerequisite Drill
    await page.locator('[data-testid="btn-start-micro-drill"]:visible').click();

    const climbTrail = page.locator('[data-testid="banner-regression-climb-trail"]:visible');
    await expect(climbTrail).toBeVisible({ timeout: 15000 });
    await expect(climbTrail).toContainText('0 / 2 Mastered');
    await expect(page.locator('[data-testid="btn-pop-regression-return"]:visible')).toBeVisible();
    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'cdg15_regression_climb_trail_0_of_2.png') });

    // Wait for real Grade 10 repair question #1 to arrive from /api/generate and solve it accurately
    await page.waitForFunction(
      () =>
        Boolean(window.__FUNDILE_ACTIVE_QUESTION__?.subskill) &&
        window.__FUNDILE_ACTIVE_QUESTION__.subskill !== '49_word_problem_speed_distance_time',
      { timeout: 15000 }
    );
    const repairAns1 = await page.evaluate(
      () => window.__FUNDILE_ACTIVE_QUESTION__?.correct_answer || window.__FUNDILE_ACTIVE_QUESTION__?.expected_answer
    );
    expect(Boolean(repairAns1)).toBe(true);
    await submitMathAnswerInWorkspace(page, repairAns1);

    // Verify progress trail advances to 1 / 2 Mastered
    await expect(climbTrail).toContainText('1 / 2 Mastered', { timeout: 15000 });

    // Load Repair Question #2 via [Next Question] and solve it accurately
    const repairSeed1 = await page.evaluate(() => window.__FUNDILE_ACTIVE_QUESTION__?.seed);
    await page.locator('[data-testid="btn-next-question"]:visible').click();
    await page.waitForFunction(
      (prevSeed) =>
        Boolean(window.__FUNDILE_ACTIVE_QUESTION__?.correct_answer) &&
        window.__FUNDILE_ACTIVE_QUESTION__?.seed !== prevSeed,
      repairSeed1,
      { timeout: 15000 }
    );
    const repairAns2 = await page.evaluate(
      () => window.__FUNDILE_ACTIVE_QUESTION__?.correct_answer || window.__FUNDILE_ACTIVE_QUESTION__?.expected_answer
    );
    await submitMathAnswerInWorkspace(page, repairAns2);

    // Verify automatic climb-back-up to a fresh seed of the parent Grade 11 archetype!
    const climbDone = page.locator('[data-testid="banner-climb-up-complete"]:visible');
    await expect(climbDone).toBeVisible({ timeout: 15000 });
    await expect(climbDone).toContainText('Climbed back up to Grade 11 Equations and inequalities');

    await page.waitForFunction(
      () => window.__FUNDILE_ACTIVE_QUESTION__?.subskill === '49_word_problem_speed_distance_time',
      { timeout: 15000 }
    );
    const climbedQuestion = await page.evaluate(() => ({
      subskill: window.__FUNDILE_ACTIVE_QUESTION__?.subskill,
      seed: window.__FUNDILE_ACTIVE_QUESTION__?.seed,
    }));
    expect(climbedQuestion.subskill).toBe('49_word_problem_speed_distance_time');
    expect(climbedQuestion.seed).not.toBe(101);

    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'cdg15_climbed_back_up_to_gr11.png') });
  });
});
