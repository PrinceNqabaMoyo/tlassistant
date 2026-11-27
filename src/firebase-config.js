import { initializeApp, getApps, getApp } from 'firebase/app';
import { getAnalytics } from 'firebase/analytics';
import {
  initializeFirestore,
  getFirestore,
  persistentLocalCache,
  persistentMultipleTabManager,
} from 'firebase/firestore';
import { getAuth } from 'firebase/auth';
import { getStorage } from 'firebase/storage';
import { firebaseConfig } from './constants/sourceDocuments';

// Singleton Firebase App initialization (safe across HMR & multi-hook imports)
export const app = getApps().length > 0 ? getApp() : initializeApp(firebaseConfig);

// Analytics only when browser online & supported
export const analytics =
  typeof window !== 'undefined' && typeof navigator !== 'undefined' && navigator.onLine !== false
    ? (() => {
        try {
          return getAnalytics(app);
        } catch {
          return null;
        }
      })()
    : null;

// Firestore singleton with IndexedDB persistentLocalCache + multi-tab synchronization
function createPersistentFirestore(firebaseApp) {
  if (typeof window === 'undefined') {
    return getFirestore(firebaseApp);
  }
  try {
    return initializeFirestore(firebaseApp, {
      localCache: persistentLocalCache({
        tabManager: persistentMultipleTabManager(),
      }),
    });
  } catch {
    // Already initialized (e.g. Vite HMR reload) or restricted storage context
    return getFirestore(firebaseApp);
  }
}

export const db = createPersistentFirestore(app);
export const auth = getAuth(app);
export const storage = getStorage(app);
