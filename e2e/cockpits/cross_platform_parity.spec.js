import path from 'path';
import { test, expect } from '@playwright/test';

/**
 * Cross-Platform Mobile, Desktop, Orientation & Standalone App Parity Gate (`MAS-4`).
 *
 * Strict Zero-Theater Compliance (Rules 0d-1 .. 0d-9):
 * - Zero conditional skips (`if (isVisible)` / `if (count > 0)` banned)
 * - Every CSS union filtered with `:visible`
 * - Grounded strictly in verified `data-testid` selectors in `src/`
 */

const ARTIFACT_DIR = 'C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f';
const BASE_URL = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:5173';

test.describe('MAS-4: 4-Form-Factor Cross-Platform Header, Profile & Logout Parity', () => {
  test('Desktop Web (1440x900) vs Desktop Standalone PWA (1366x820): Unified Header, Install-App gating & Profile Modal', async ({ browser }) => {
    // 1. Desktop Browser Context (1440x900)
    const webCtx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    const webPage = await webCtx.newPage();
    await webPage.goto(`${BASE_URL}/`, { waitUntil: 'domcontentloaded' });
    await webPage.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await webPage.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-web',
        name: 'Lesedi Khumalo',
        email: 'lesedi.web@fundile.test',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
      });
    });

    await expect(webPage.locator('[data-testid="sota-global-header"]:visible')).toBeVisible({ timeout: 10000 });
    await expect(webPage.locator('[data-testid="btn-open-logout-modal"]:visible')).toBeVisible();
    await webPage.locator('[data-testid="btn-user-profile"]:visible').click();
    await expect(webPage.locator('[data-testid="account-menu-popover"]:visible')).toBeVisible();
    await expect(webPage.locator('[data-testid="btn-menu-install-app"]:visible')).toBeVisible();
    await webCtx.close();

    // 2. Desktop Installed Standalone PWA Context (1366x820 + standalone display-mode)
    const pwaCtx = await browser.newContext({ viewport: { width: 1366, height: 820 } });
    await pwaCtx.addInitScript(() => {
      const origMatchMedia = window.matchMedia.bind(window);
      window.matchMedia = (query) => {
        if (String(query).includes('display-mode: standalone')) {
          return {
            matches: true,
            media: query,
            onchange: null,
            addListener: () => {},
            removeListener: () => {},
            addEventListener: () => {},
            removeEventListener: () => {},
            dispatchEvent: () => false,
          };
        }
        return origMatchMedia(query);
      };
    });
    const pwaPage = await pwaCtx.newPage();
    await pwaPage.goto(`${BASE_URL}/`, { waitUntil: 'domcontentloaded' });
    await pwaPage.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await pwaPage.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-pwa',
        name: 'Lesedi Khumalo',
        email: 'lesedi.pwa@fundile.test',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
        isSuperAdmin: false,
      });
    });

    await expect(pwaPage.locator('[data-testid="sota-global-header"]:visible')).toBeVisible({ timeout: 10000 });
    await pwaPage.locator('[data-testid="btn-user-profile"]:visible').click();
    await expect(pwaPage.locator('[data-testid="account-menu-popover"]:visible')).toBeVisible();
    // Standalone app hides "Install Desktop or Mobile App"
    await expect(pwaPage.locator('[data-testid="btn-menu-install-app"]')).toHaveCount(0);
    await pwaPage.locator('[data-testid="btn-menu-open-profile"]:visible').click();
    await expect(pwaPage.locator('[data-testid="profile-modal-role-title"]:visible')).toContainText('Learner Profile & Settings');
    await pwaCtx.close();
  });

  test('Mobile Portrait (390x844) & Mobile Landscape (844x390): Unclipped Desk Name, Single Workspace Bar, Persistent Scrolled Account/Logout & Role-Aware Profile', async ({ page }) => {
    // 1. Mobile Portrait (390x844)
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto(`${BASE_URL}/`, { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => typeof window.__FUNDILE_SWITCH_PERSONA__ === 'function', { timeout: 15000 });

    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'sch-gr10-mob',
        name: 'Lesedi Khumalo',
        email: 'lesedi.mob@fundile.test',
        role: 'student',
        type: 'student',
        grade: 10,
        school: 'Westville High School',
        assignedTasks: [],
      });
      window.studentStore.setEnabledSubjects(['accounting', 'mathematics']);
      window.studentStore.completeDiagnostic('accounting', 75);
    });

    // Global Header is visible on Mobile Desk (no longer hidden md:block)
    await expect(page.locator('[data-testid="sota-global-header"]:visible')).toBeVisible({ timeout: 10000 });
    await expect(page.locator('[data-testid="btn-open-logout-modal"]:visible')).toBeVisible();

    // Unclipped Learner Name on Mobile Desk (must be wide enough for full name, never crushed to 1-letter 'L')
    const deskName = page.locator('[data-testid="mobile-desk-learner-name"]:visible');
    await expect(deskName).toBeVisible();
    await expect(deskName).toContainText('Lesedi Khumalo');
    const nameBox = await deskName.boundingBox();
    expect(nameBox.width).toBeGreaterThan(120);

    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_mobile_1_desk_portrait.png') });

    // Enter Accounting Workspace on Mobile Portrait
    await page.locator('[data-testid="mob-mode-self-paced"]:visible').click();
    const openSessionBtn = page.locator('[data-testid="btn-open-subject-session"]:visible').first();
    await expect(openSessionBtn).toBeVisible({ timeout: 10000 });
    await openSessionBtn.click();

    await expect(page.locator('[data-testid="question-surface"]:visible')).toBeVisible({ timeout: 20000 });
    await expect(page.locator('[data-testid="question-card"]:visible')).toBeVisible({ timeout: 20000 });
    // Global header auto-collapses inside mobile question workspace so only ONE sticky bar is visible
    await expect(page.locator('[data-testid="sota-global-header"]:visible')).toHaveCount(0);

    // Scroll down inside the workspace and verify persistent Account & Logout reachability!
    await page.evaluate(() => {
      window.scrollTo(0, 500);
      document.querySelectorAll('div').forEach((el) => {
        if (el.scrollHeight > el.clientHeight + 80) {
          el.scrollTop = 350;
        }
      });
    });

    const wsAccountBtn = page.locator('[data-testid="btn-workspace-account"]:visible');
    const wsLogoutBtn = page.locator('[data-testid="btn-workspace-logout"]:visible');
    await expect(wsAccountBtn).toBeVisible();
    await expect(wsLogoutBtn).toBeVisible();

    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_mobile_2_workspace_scrolled_portrait.png') });

    // Verify Workspace Logout Confirmation Modal opens cleanly on Mobile
    await wsLogoutBtn.click();
    await expect(page.locator('[data-testid="btn-confirm-logout"]:visible')).toBeVisible();
    await page.getByRole('button', { name: 'Cancel' }).click();

    // Return to Mobile Desk
    await page.locator('[data-testid="tab-desk"]:visible').click();
    await expect(page.locator('[data-testid="sota-global-header"]:visible')).toBeVisible({ timeout: 10000 });

    // 2. Rotate to Mobile Landscape (844x390) & Switch to Educator Persona to verify Role-Aware Profile Modal & Confirmed Sign-Out
    await page.setViewportSize({ width: 844, height: 390 });
    await page.evaluate(() => {
      window.__FUNDILE_SWITCH_PERSONA__({
        id: 'tch-gr10-mob',
        name: 'Mrs. Z. Mthembu',
        email: 'zmthembu@westville.edu.za',
        role: 'teacher',
        type: 'teacher',
        schoolName: 'Westville High School',
        isSuperAdmin: false,
      });
    });

    await expect(page.locator('[data-testid="sota-global-header"]:visible')).toBeVisible({ timeout: 10000 });
    await page.locator('[data-testid="btn-user-profile"]:visible').click();
    await expect(page.locator('[data-testid="account-menu-popover"]:visible')).toBeVisible();
    await page.locator('[data-testid="btn-menu-open-profile"]:visible').click();

    const roleTitle = page.locator('[data-testid="profile-modal-role-title"]:visible');
    await expect(roleTitle).toBeVisible();
    await expect(roleTitle).toContainText('Educator Profile & Settings');

    // Verify 2-step Sign-Out confirmation guard inside UserProfileModal
    await page.locator('[data-testid="btn-user-sign-out"]:visible').click();
    await expect(page.locator('[data-testid="btn-confirm-profile-sign-out"]:visible')).toBeVisible();

    await page.screenshot({ path: path.join(ARTIFACT_DIR, 'sota_mobile_3_landscape_profile.png') });
  });
});
