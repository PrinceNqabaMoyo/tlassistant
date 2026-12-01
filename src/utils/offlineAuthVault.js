/**
 * SOTA-Secure Offline Authentication Vault (Web Crypto API)
 * - Uses PBKDF2-SHA256 (150,000 iterations, 128-bit CSPRNG salt) + AES-256-GCM authenticated encryption.
 * - Keyed by SHA-256(normalizedEmail) so zero email addresses, passwords, or minor PII exist in plaintext at rest (POPIA Sec 35).
 * - Strictly strips isOwner / isSuperAdmin privileges on both enrollment and unlock (Rule 0d-2).
 * - Enforces a 14-day cryptographic lease before requiring fresh online Firebase Auth.
 */

export const OFFLINE_VAULT_PREFIX = 'fundile_offline_auth_vault_v1_';
const PBKDF2_ITERATIONS = 150000;
const OFFLINE_LEASE_MS = 14 * 24 * 60 * 60 * 1000; // 14 days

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

async function hashEmailKey(email) {
  const normalized = String(email || '').trim().toLowerCase();
  const data = new TextEncoder().encode(`fundile-offline-email-v1:${normalized}`);
  const digest = await window.crypto.subtle.digest('SHA-256', data);
  const bytes = new Uint8Array(digest);
  return Array.from(bytes)
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('')
    .slice(0, 32);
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

function sanitizeOfflineProfile(uid, email, userData = {}) {
  const safeRole = ['student', 'parent', 'teacher', 'school_admin', 'school'].includes(userData.role)
    ? userData.role
    : 'student';

  return {
    uid,
    email: String(email || '').trim().toLowerCase(),
    emailVerified: true,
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
    subscriptionStatus: userData.subscriptionStatus || 'active',
    subscriptionExpiry: userData.subscriptionExpiry || null,
    paymentStatus: userData.paymentStatus || null,
    paymentReference: userData.paymentReference || null,
    // Rule 0d-2: Super Admin / Owner clearance is strictly forbidden offline
    isOwner: false,
    isSuperAdmin: false,
  };
}

/**
 * Encrypts and stores a non-privileged profile verifier after a verified online Firebase sign-in.
 */
export async function enrollOfflineAuthVault(email, password, uid, userData = {}) {
  if (!hasWebCrypto() || !email || !password || !uid) return false;
  try {
    const emailHash = await hashEmailKey(email);
    const salt = window.crypto.getRandomValues(new Uint8Array(16));
    const iv = window.crypto.getRandomValues(new Uint8Array(12));
    const aesKey = await deriveAesGcmKey(password, salt);

    const payload = sanitizeOfflineProfile(uid, email, userData);
    const plaintext = new TextEncoder().encode(JSON.stringify(payload));
    const encryptedBuf = await window.crypto.subtle.encrypt(
      { name: 'AES-GCM', iv },
      aesKey,
      plaintext
    );

    const record = {
      v: 1,
      salt: bytesToBase64(salt),
      iv: bytesToBase64(iv),
      ct: bytesToBase64(new Uint8Array(encryptedBuf)),
      enrolledAt: Date.now(),
      expiresAt: Date.now() + OFFLINE_LEASE_MS,
    };

    window.localStorage.setItem(OFFLINE_VAULT_PREFIX + emailHash, JSON.stringify(record));
    return true;
  } catch {
    return false;
  }
}

/**
 * Verifies password offline via PBKDF2-SHA256 + AES-256-GCM decryption.
 * Returns { ok: true, profile } on exact cryptographic match within lease, or { ok: false, reason }.
 */
export async function verifyOfflineAuthVault(email, password) {
  if (!hasWebCrypto() || !email || !password) {
    return { ok: false, reason: 'unavailable' };
  }
  try {
    const emailHash = await hashEmailKey(email);
    const raw = window.localStorage.getItem(OFFLINE_VAULT_PREFIX + emailHash);
    if (!raw) {
      return { ok: false, reason: 'not_enrolled' };
    }

    const record = JSON.parse(raw);
    if (!record || record.v !== 1 || !record.salt || !record.iv || !record.ct) {
      return { ok: false, reason: 'corrupt' };
    }
    if (Date.now() > Number(record.expiresAt || 0)) {
      window.localStorage.removeItem(OFFLINE_VAULT_PREFIX + emailHash);
      return { ok: false, reason: 'expired' };
    }

    const salt = base64ToBytes(record.salt);
    const iv = base64ToBytes(record.iv);
    const ct = base64ToBytes(record.ct);
    const aesKey = await deriveAesGcmKey(password, salt);

    const decryptedBuf = await window.crypto.subtle.decrypt(
      { name: 'AES-GCM', iv },
      aesKey,
      ct
    );
    const parsed = JSON.parse(new TextDecoder().decode(decryptedBuf));
    if (!parsed || !parsed.uid) {
      return { ok: false, reason: 'corrupt' };
    }

    // Re-enforce Rule 0d-2 privilege stripping defensively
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
    return { ok: false, reason: 'invalid_credentials' };
  }
}
