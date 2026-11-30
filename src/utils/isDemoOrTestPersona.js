/**
 * Distinguishes explicit Sandbox / Mock School / Automated Test / Super Admin Oversight
 * personas from real newly registered live users so real accounts see clean empty states
 * instead of pre-populated fictional Westville High School cohorts.
 */
export function isDemoOrTestPersona(currentUser) {
  if (!currentUser) return true;
  if (currentUser.isRealAccountPreview === true) return false;
  if (currentUser.isMockPersona || currentUser.isSuperAdmin || currentUser.isOwner) return true;
  const id = String(currentUser.id || currentUser.uid || '');
  if (!id || /^(fac-|par-|sch-|ind-|parent_default|tch_demo)/.test(id)) return true;
  const email = String(currentUser.email || '').toLowerCase();
  if (!email || email.endsWith('.test') || email.includes('fundile.test') || email.endsWith('@example.com') || email === 'sithole@school.co.za' || email === 'guardian@fundile.co.za') {
    return true;
  }
  return false;
}
