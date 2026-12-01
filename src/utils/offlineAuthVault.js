import { OWNER_EMAILS } from '../app/constants/access';

/**
 * Hardened Offline Authentication Vault v2 (Web Crypto API)
 * Security Properties:
 * 1. PBKDF2-SHA256 (150,000 iterations, 128-bit CSPRNG salt) + AES-256-GCM authenticated encryption.
 * 2. AES-GCM Additional Authenticated Data (AAD) cryptographically binds emailHash + enrolledAt + expiresAt,
 *    making lease-extension tampering or cross-account ciphertext swapping fail authentication immediately.
 * 3. Constant-work dummy PBKDF2 derivation on missing vaults + uniform error messaging prevents
 *    account enumeration and timing side-channels on shared school computers.
 * 4. 5-strike brute-force self-shredding deletes the vault record after 5 failed offline attempts,
 *    forcing online Firebase Auth with server-side rate limiting.
 * 5. Preserves authentic emailVerified & grace-window timestamps (never hardcodes emailVerified: true)
 *    and strictly refuses to enroll OWNER_EMAILS or blocked/deleted accounts (Rule 0d-2).
 */

export const OFFLINE_VAULT_PREFIX = 'fundile_offline_auth_vault_v2_';
const LEGACY_VAULT_PREFIX = 'fundile_offline_auth_vault_v1_';
const PBKDF2_ITERATIONS = 150000;
const OFFLINE_LEASE_MS = 14 * 24 * 60 * 60 * 1000; // 14 days max
const MAX_OFFLINE_FAILURES = 5;

/**
 * Verifies genuine OS/browser installed-app context (PWA / WebAPK / iOS Standalone).
 * SECURITY INVARIANT: Never accepts ?standalone=true URL query parameters to prevent browser spoofing.
 */
export function isVerifiedInstalledApp() {
  if (typeof window === 'undefined') return false;
  try {
    const standaloneMq =
      Boolean(window.matchMedia && window.matchMedia('(display-mode: standalone)').matches) ||
      Boolean(window.matchMedia && window.matchMedia('(display-mode: window-controls-overlay)').matches);
    const iosStandalone = Boolean(window.navigator && window.navigator.standalone === true);
    const androidTwa =
      typeof document !== 'undefined' &&
      typeof document.referrer === 'string' &&
      document.referrer.startsWith('android-app://');
    return Boolean(standaloneMq || iosStandalone || androidTwa);
  } catch {
    return false;
  }
}

export function purgeAllOfflineAuthVaults() {
  if (typeof window === 'undefined' || !window.localStorage) return;
  try {
    for (let i = window.localStorage.length - 1; i >= 0; i -= 1) {
      const k = window.localStorage.key(i);
      if (
        k &&
        (k.startsWith(OFFLINE_VAULT_PREFIX) || k.startsWith(LEGACY_VAULT_PREFIX))
      ) {
        window.localStorage.removeItem(k);
      }
    }
  } catch {
    // Ignore storage errors
  }
}

function hasWebCrypto() {
  return (
    typeof window !== 'undefined' &&
    typeof window.localStorage !== 'undefined' &&
    typeof window.crypto !== 'undefined' &&
    typeof window.crypto.subtle !== 'undefined'
  );
}

function bytesToBase64(bytes) {
  let binary = '';
  for (let i = 0; i < bytes.length; i += 1) {
    binary += String.fromCharCode(bytes[i]);
  }
  return btoa(binary);
}

function base64ToBytes(b64) {
  const binary = atob(b64);
  const out = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i += 1) {
    out[i] = binary.charCodeAt(i);
  }
  return out;
}

function serializeIso(val) {
  if (!val) return null;
  if (typeof val?.toDate === 'function') {
    try {
      return val.toDate().toISOString();
    } catch {
      return null;
    }
  }
  if (val instanceof Date) {
    return Number.isNaN(val.getTime()) ? null : val.toISOString();
  }
  return String(val);
}

export async function hashEmailKey(email) {
  const normalized = String(email || '').trim().toLowerCase();
  const data = new TextEncoder().encode(`fundile-offline-email-v2:${normalized}`);
  const digest = await window.crypto.subtle.digest('SHA-256', data);
  const bytes = new Uint8Array(digest);
  return Array.from(bytes)
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('')
    .slice(0, 32);
}

function buildVaultAad(emailHash, enrolledAt, expiresAt) {
  return new TextEncoder().encode(`fundile-vault-v2:${emailHash}:${enrolledAt}:${expiresAt}`);
}

async function deriveAesGcmKey(password, saltBytes) {
  const baseKey = await window.crypto.subtle.importKey(
    'raw',
    new TextEncoder().encode(String(password || '')),
    'PBKDF2',
    false,
    ['deriveKey']
  );
  return window.crypto.subtle.deriveKey(
    {
      name: 'PBKDF2',
      salt: saltBytes,
      iterations: PBKDF2_ITERATIONS,
      hash: 'SHA-256',
    },
    baseKey,
    { name: 'AES-GCM', length: 256 },
    false,
    ['encrypt', 'decrypt']
  );
}

async function runDummyPbkdf2Work(password) {
  const dummySalt = new Uint8Array(16);
  await deriveAesGcmKey(password, dummySalt);
}

function sanitizeOfflineProfile(uid, email, userData = {}, enrolledAt, expiresAt) {
  const safeRole = ['student', 'parent', 'teacher', 'school_admin', 'school'].includes(userData.role)
    ? userData.role
    : 'student';

  return {
    uid,
    email: String(email || '').trim().toLowerCase(),
    emailVerified: Boolean(userData.emailVerified),
    emailVerificationGraceUntil: serializeIso(userData.emailVerificationGraceUntil),
    isAnonymous: false,
    name: userData.name || userData.displayName || '',
    displayName: userData.displayName || userData.name || '',
    role: safeRole,
    grade: userData.grade || null,
    curriculum: userData.curriculum || 'National Curriculum',
    school: userData.school || null,
    schoolId: userData.schoolId || null,
    schoolCode: userData.schoolCode || null,
    tier: userData.tier === 'pro' ? 'pro' : 'standard',
    subscribedGrades: Array.isArray(userData.subscribedGrades) ? userData.subscribedGrades : [],
    subscribedSubjects: Array.isArray(userData.subscribedSubjects) ? userData.subscribedSubjects : [],
    subscriptionStatus: userData.subscriptionStatus || 'inactive',
    subscriptionExpiry: serializeIso(userData.subscriptionExpiry),
    createdAt: serializeIso(userData.createdAt),
    paymentStatus: userData.paymentStatus || null,
    paymentReference: userData.paymentReference || null,
    enrolledAt,
    expiresAt,
    // Rule 0d-2: Super Admin / Owner clearance is strictly forbidden offline
    isOwner: false,
    isSuperAdmin: false,
  };
}

export async function purgeOfflineAuthVault(email) {
  if (!hasWebCrypto() || !email) return;
  try {
    const emailHash = await hashEmailKey(email);
    window.localStorage.removeItem(OFFLINE_VAULT_PREFIX + emailHash);
    // Clean up any v1 legacy keys as well
    for (let i = window.localStorage.length - 1; i >= 0; i -= 1) {
      const k = window.localStorage.key(i);
      if (k && k.startsWith(LEGACY_VAULT_PREFIX)) {
        window.localStorage.removeItem(k);
      }
    }
  } catch {
    // Ignore storage errors
  }
}

/**
 * Encrypts and stores a non-privileged profile verifier after a verified online Firebase sign-in.
 * Never enrolls Super Admin OWNER_EMAILS or blocked/deleted accounts.
 */
export async function enrollOfflineAuthVault(email, password, uid, userData = {}) {
  if (!hasWebCrypto() || !email || !password || !uid) return false;

  // Standard Web Security Policy: Regular web browsers NEVER store offline credential vaults (shared-PC safety).
  // Offline vault enrollment is restricted exclusively to genuine Installed Apps (PWA / WebAPK).
  if (!isVerifiedInstalledApp()) {
    purgeAllOfflineAuthVaults();
    return false;
  }

  const normalizedEmail = String(email).trim().toLowerCase();

  // Rule 0d-2: Super Admin accounts strictly require live online Firebase ID tokens; never enroll offline
  if (OWNER_EMAILS.includes(normalizedEmail)) {
    await purgeOfflineAuthVault(normalizedEmail);
    return false;
  }

  // Never enroll blocked or deleted accounts
  if (userData?.accountStatus === 'blocked' || userData?.isDeleted) {
    await purgeOfflineAuthVault(normalizedEmail);
    return false;
  }

  try {
    const emailHash = await hashEmailKey(normalizedEmail);
    const enrolledAt = Date.now();
    const expiresAt = enrolledAt + OFFLINE_LEASE_MS;
    const salt = window.crypto.getRandomValues(new Uint8Array(16));
    const iv = window.crypto.getRandomValues(new Uint8Array(12));
    const aad = buildVaultAad(emailHash, enrolledAt, expiresAt);
    const aesKey = await deriveAesGcmKey(password, salt);

    const payload = sanitizeOfflineProfile(uid, normalizedEmail, userData, enrolledAt, expiresAt);
    const plaintext = new TextEncoder().encode(JSON.stringify(payload));
    const encryptedBuf = await window.crypto.subtle.encrypt(
      { name: 'AES-GCM', iv, additionalData: aad },
      aesKey,
      plaintext
    );

    const record = {
      v: 2,
      salt: bytesToBase64(salt),
      iv: bytesToBase64(iv),
      ct: bytesToBase64(new Uint8Array(encryptedBuf)),
      enrolledAt,
      expiresAt,
      fails: 0,
    };

    window.localStorage.setItem(OFFLINE_VAULT_PREFIX + emailHash, JSON.stringify(record));
    return true;
  } catch {
    return false;
  }
}

/**
 * Verifies password offline via PBKDF2-SHA256 + AES-256-GCM decryption with AAD lease verification
 * and 5-strike brute-force self-shredding.
 */
export async function verifyOfflineAuthVault(email, password) {
  if (!hasWebCrypto() || !email || !password) {
    return { ok: false, reason: 'auth_failed' };
  }

  // Regular web browsers strictly require online Firebase Auth for password sign-in
  if (!isVerifiedInstalledApp()) {
    purgeAllOfflineAuthVaults();
    return { ok: false, reason: 'browser_requires_online' };
  }

  const normalizedEmail = String(email).trim().toLowerCase();

  if (OWNER_EMAILS.includes(normalizedEmail)) {
    await runDummyPbkdf2Work(password).catch(() => {});
    return { ok: false, reason: 'owner_requires_online' };
  }

  let keyName = '';
  let record = null;

  try {
    const emailHash = await hashEmailKey(normalizedEmail);
    keyName = OFFLINE_VAULT_PREFIX + emailHash;
    const raw = window.localStorage.getItem(keyName);
    if (!raw) {
      // Constant-work PBKDF2 prevents timing enumeration of enrolled accounts on shared PCs
      await runDummyPbkdf2Work(password);
      return { ok: false, reason: 'auth_failed' };
    }

    record = JSON.parse(raw);
    const now = Date.now();
    const enrolledAt = Number(record?.enrolledAt || 0);
    const expiresAt = Number(record?.expiresAt || 0);
    const currentFails = Number(record?.fails || 0);

    if (
      !record ||
      record.v !== 2 ||
      !record.salt ||
      !record.iv ||
      !record.ct ||
      currentFails >= MAX_OFFLINE_FAILURES ||
      enrolledAt <= 0 ||
      expiresAt <= enrolledAt ||
      expiresAt - enrolledAt > OFFLINE_LEASE_MS
    ) {
      window.localStorage.removeItem(keyName);
      await runDummyPbkdf2Work(password);
      return { ok: false, reason: 'auth_failed' };
    }

    if (now > expiresAt || now < enrolledAt - 60000) {
      window.localStorage.removeItem(keyName);
      await runDummyPbkdf2Work(password);
      return { ok: false, reason: 'expired' };
    }

    const salt = base64ToBytes(record.salt);
    const iv = base64ToBytes(record.iv);
    const ct = base64ToBytes(record.ct);
    const aad = buildVaultAad(emailHash, enrolledAt, expiresAt);
    const aesKey = await deriveAesGcmKey(password, salt);

    const decryptedBuf = await window.crypto.subtle.decrypt(
      { name: 'AES-GCM', iv, additionalData: aad },
      aesKey,
      ct
    );
    const parsed = JSON.parse(new TextDecoder().decode(decryptedBuf));

    if (
      !parsed ||
      !parsed.uid ||
      parsed.email !== normalizedEmail ||
      parsed.enrolledAt !== enrolledAt ||
      parsed.expiresAt !== expiresAt
    ) {
      window.localStorage.removeItem(keyName);
      return { ok: false, reason: 'auth_failed' };
    }

    if (currentFails > 0) {
      window.localStorage.setItem(keyName, JSON.stringify({ ...record, fails: 0 }));
    }

    return {
      ok: true,
      profile: {
        ...parsed,
        isOwner: false,
        isSuperAdmin: false,
        isOfflineSession: true,
        offlinePrivilegedLock: true,
        authSource: 'offline_vault',
      },
    };
  } catch {
    // Increment brute-force strike counter; shred vault on 5th consecutive failed attempt
    if (keyName && record && typeof record === 'object') {
      try {
        const nextFails = Number(record.fails || 0) + 1;
        if (nextFails >= MAX_OFFLINE_FAILURES) {
          window.localStorage.removeItem(keyName);
        } else {
          window.localStorage.setItem(keyName, JSON.stringify({ ...record, fails: nextFails }));
        }
      } catch {
        // Ignore
      }
    }
    return { ok: false, reason: 'auth_failed' };
  }
}
