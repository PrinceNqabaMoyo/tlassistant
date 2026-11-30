import { getAuth } from 'firebase/auth';

/**
 * Builds JSON headers with optional Firebase ID Bearer token when a user is signed in.
 */
export async function getOptionalAuthHeaders(extraHeaders = {}) {
  const headers = {
    'Content-Type': 'application/json',
    ...extraHeaders,
  };
  try {
    const auth = getAuth();
    if (auth?.currentUser) {
      const idToken = await auth.currentUser.getIdToken();
      if (idToken) {
        headers.Authorization = `Bearer ${idToken}`;
      }
    }
  } catch {
    // Unauthenticated or offline session
  }
  return headers;
}
