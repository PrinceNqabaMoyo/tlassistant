import { useState, useEffect } from 'react';
import {
    onAuthStateChanged,
    createUserWithEmailAndPassword,
    signInWithEmailAndPassword,
    signOut,
    signInAnonymously,
    signInWithCustomToken,
} from 'firebase/auth';
import { doc, setDoc, getDoc, updateDoc, onSnapshot } from 'firebase/firestore';
import {
    app as singletonApp,
    auth as singletonAuth,
    db as singletonDb,
    storage as singletonStorage,
} from '../firebase-config';
import { OWNER_EMAILS } from '../app/constants/access';
import {
    enrollOfflineAuthVault,
    purgeOfflineAuthVault,
    verifyOfflineAuthVault,
} from '../utils/offlineAuthVault';

const VERIFIED_PROFILE_PREFIX = 'fundile_verified_profile_v1_';

const isBrowserOnline = () =>
    typeof navigator === 'undefined' ? true : navigator.onLine !== false;

const serializeExpiry = (expiryValue) => {
    if (!expiryValue) return null;
    if (expiryValue?.toDate) {
        try {
            return expiryValue.toDate().toISOString();
        } catch {
            return null;
        }
    }
    if (expiryValue instanceof Date) {
        return isNaN(expiryValue.getTime()) ? null : expiryValue.toISOString();
    }
    return String(expiryValue);
};

/**
 * Saves a sanitized, non-escalating verified profile snapshot keyed strictly by Firebase Auth UID.
 * SECURITY INVARIANT (Rule 0d-2): Never persists isOwner or isSuperAdmin privilege flags.
 */
const saveVerifiedProfileSnapshot = (uid, userData = {}) => {
    if (!uid || typeof window === 'undefined' || !window.localStorage) return;
    try {
        const safeRole = ['student', 'parent', 'teacher', 'school_admin', 'school'].includes(userData.role)
            ? userData.role
            : 'student';
        const safeSnapshot = {
            uid,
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
            subscriptionStatus: userData.subscriptionStatus || null,
            subscriptionExpiry: serializeExpiry(userData.subscriptionExpiry),
            createdAt: serializeExpiry(userData.createdAt),
            emailVerificationGraceUntil: serializeExpiry(userData.emailVerificationGraceUntil),
            paymentStatus: userData.paymentStatus || null,
            paymentReference: userData.paymentReference || null,
            hasUploadedPop: Boolean(userData.hasUploadedPop),
            cachedAt: new Date().toISOString(),
        };
        window.localStorage.setItem(VERIFIED_PROFILE_PREFIX + uid, JSON.stringify(safeSnapshot));
    } catch {
        // Ignore storage quota errors
    }
};

const readVerifiedProfileSnapshot = (uid) => {
    if (!uid || typeof window === 'undefined' || !window.localStorage) return null;
    try {
        const raw = window.localStorage.getItem(VERIFIED_PROFILE_PREFIX + uid);
        if (!raw) return null;
        const parsed = JSON.parse(raw);
        if (!parsed || parsed.uid !== uid) return null;
        // Strip any tampered privilege fields defensively
        delete parsed.isOwner;
        delete parsed.isSuperAdmin;
        return parsed;
    } catch {
        return null;
    }
};

const clearVerifiedProfileSnapshot = (uid) => {
    if (!uid || typeof window === 'undefined' || !window.localStorage) return;
    try {
        window.localStorage.removeItem(VERIFIED_PROFILE_PREFIX + uid);
    } catch {
        // Ignore
    }
};

const buildPaymentReference = (uid = '') => {
    const normalizedUid = String(uid).replace(/[^a-zA-Z0-9]/g, '').toUpperCase();
    return normalizedUid ? `FND-${normalizedUid.slice(0, 12)}` : 'FND-REF';
};

/** Check if Dec 1 auto-upgrade should trigger */
const shouldAutoUpgradeGrade = () => {
    const now = new Date();
    return now.getMonth() >= 11; // December = month 11
};

/** Check if subscription has expired */
const checkSubscriptionExpiry = (expiryValue, isOwner) => {
    if (isOwner) return false; // owners never expire
    if (!expiryValue) return true; // no expiry set = expired (no trial)
    let expiryDate;
    if (expiryValue?.toDate) {
        expiryDate = expiryValue.toDate();
    } else if (expiryValue instanceof Date) {
        expiryDate = expiryValue;
    } else {
        expiryDate = new Date(expiryValue);
    }
    if (isNaN(expiryDate.getTime())) return false;
    return new Date() > expiryDate;
};

/** Auto-upgrade: if Dec 1+ and max grade < 12, add next grade */
const getAutoUpgradedGrades = (subscribedGrades) => {
    if (!shouldAutoUpgradeGrade()) return null;
    if (!Array.isArray(subscribedGrades) || subscribedGrades.length === 0) return null;
    const maxGrade = Math.max(...subscribedGrades);
    if (maxGrade >= 12) return null;
    const nextGrade = maxGrade + 1;
    if (subscribedGrades.includes(nextGrade)) return null;
    return [...subscribedGrades, nextGrade];
};

const resolvePaymentStatus = (userData = {}, isOwner = false) => {
    if (isOwner) return 'approved';
    if (userData.paymentStatus) return userData.paymentStatus;
    if (userData.subscriptionExpiry && !checkSubscriptionExpiry(userData.subscriptionExpiry, false)) return 'approved';
    if (userData.hasUploadedPop) return 'pending_review';
    return 'not_submitted';
};

const resolveSubscriptionStatus = (userData = {}, isOwner = false) => {
    if (isOwner) return 'active';

    if (userData.subscriptionStatus) {
        if (userData.subscriptionStatus === 'active' && checkSubscriptionExpiry(userData.subscriptionExpiry, false)) {
            return 'expired';
        }
        return userData.subscriptionStatus;
    }

    if (!userData.subscriptionExpiry) {
        return 'inactive';
    }

    return checkSubscriptionExpiry(userData.subscriptionExpiry, false) ? 'expired' : 'active';
};

const buildSubscriptionFields = (isOwner = false, userData = {}) => ({
    paymentStatus: resolvePaymentStatus(userData, isOwner),
    subscriptionStatus: resolveSubscriptionStatus(userData, isOwner),
    hasUploadedPop: userData.hasUploadedPop ?? false,
    lastPaymentSubmittedAt: userData.lastPaymentSubmittedAt ?? null,
    lastPaymentReference: userData.lastPaymentReference ?? null,
    lastApprovedPaymentId: userData.lastApprovedPaymentId ?? null,
    lastRequestedGrade: userData.lastRequestedGrade ?? null,
});

export const useAuthentication = () => {
    const [currentUser, setCurrentUser] = useState(null);
    const [authLoading, setAuthLoading] = useState(true);
    const [userRole, setUserRole] = useState(null);
    const [subscriptionExpired, setSubscriptionExpired] = useState(false);
    const [isOffline, setIsOffline] = useState(() => !isBrowserOnline());
    const [auth] = useState(() => singletonAuth);
    const [db] = useState(() => singletonDb);
    const [storage] = useState(() => singletonStorage);

    useEffect(() => {
        if (typeof window === 'undefined') return undefined;

        const handleOnline = () => setIsOffline(false);
        const handleOffline = () => setIsOffline(true);

        window.addEventListener('online', handleOnline);
        window.addEventListener('offline', handleOffline);
        return () => {
            window.removeEventListener('online', handleOnline);
            window.removeEventListener('offline', handleOffline);
        };
    }, []);

    // Initialize Auth & Firestore listeners once on mount using persistent IndexedDB singleton
    useEffect(() => {
        try {
            const authInstance = singletonAuth;
            const dbInstance = singletonDb;

            if (typeof window !== 'undefined' && singletonApp) {
                window.__FUNDILE_FIREBASE_AUTH__ = authInstance;
                window.__FUNDILE_SIGN_IN_CUSTOM_TOKEN__ = (customToken) =>
                    signInWithCustomToken(authInstance, customToken);
            }

            let unsubUserDoc = null;

            const hydrateFromVerifiedFallback = (user) => {
                const cachedProfile = readVerifiedProfileSnapshot(user.uid) || {};
                const subscriptionFields = buildSubscriptionFields(false, cachedProfile);
                const resolvedPaymentReference =
                    cachedProfile.paymentReference || buildPaymentReference(user.uid);
                const expired = checkSubscriptionExpiry(cachedProfile.subscriptionExpiry, false);

                setSubscriptionExpired(expired);
                setCurrentUser({
                    ...cachedProfile,
                    uid: user.uid,
                    email: user.email || `anon_${user.uid}@explore.fundile.com`,
                    emailVerified: user.emailVerified,
                    isAnonymous: user.isAnonymous,
                    // Rule 0d-2: Never grant Super Admin clearance from offline fallback cache
                    isOwner: false,
                    isSuperAdmin: false,
                    isOfflineSession: !isBrowserOnline(),
                    offlinePrivilegedLock: !isBrowserOnline(),
                    tier: cachedProfile.tier === 'pro' ? 'pro' : 'standard',
                    subscriptionExpired: expired,
                    paymentReference: resolvedPaymentReference,
                    ...subscriptionFields,
                    subscribedGrades: cachedProfile.subscribedGrades || [],
                    subscribedSubjects: cachedProfile.subscribedSubjects || [],
                });
                setUserRole(cachedProfile.role || 'student');
                setAuthLoading(false);
            };

            const unsubscribe = onAuthStateChanged(authInstance, async (user) => {
                if (unsubUserDoc) {
                    unsubUserDoc();
                    unsubUserDoc = null;
                }

                if (user) {
                    const onlineAtAuth = isBrowserOnline();
                    let verifiedOnlineOwnerToken = false;

                    // Skip blocking network reload when offline, and cap online reload at 3.5s for flaky mobile links
                    if (onlineAtAuth) {
                        try {
                            await Promise.race([
                                user.reload(),
                                new Promise((resolve) => setTimeout(resolve, 3500)),
                            ]);
                        } catch (reloadErr) {
                            console.warn('User auth reload skipped:', reloadErr);
                        }
                    }

                    const matchesOwnerIdentity =
                        OWNER_EMAILS.includes(user.email) && user.emailVerified === true;

                    // Rule 0d-2: Super Admin write clearance strictly requires live online ID token verification
                    if (matchesOwnerIdentity && isBrowserOnline()) {
                        try {
                            const idToken = await user.getIdToken();
                            verifiedOnlineOwnerToken = Boolean(idToken);
                        } catch {
                            verifiedOnlineOwnerToken = false;
                        }
                    }

                    const isOwner = matchesOwnerIdentity && verifiedOnlineOwnerToken;

                    unsubUserDoc = onSnapshot(
                        doc(dbInstance, 'users', user.uid),
                        { includeMetadataChanges: true },
                        async (userDoc) => {
                            try {
                                const fromCache = Boolean(userDoc.metadata?.fromCache);
                                const currentlyOnline = isBrowserOnline();

                                if (userDoc.exists()) {
                                    const userData = userDoc.data();

                                    // Immediately log out blocked or deleted users & shred any offline vault
                                    if (userData.accountStatus === 'blocked' || userData.isDeleted) {
                                        clearVerifiedProfileSnapshot(user.uid);
                                        await purgeOfflineAuthVault(user.email || userData.email);
                                        await signOut(authInstance);
                                        setCurrentUser(null);
                                        setUserRole(null);
                                        setAuthLoading(false);
                                        return;
                                    }

                                    // Persist non-escalating verified snapshot for instant future offline launches
                                    saveVerifiedProfileSnapshot(user.uid, userData);

                                    const effectiveIsOwner = isOwner && currentlyOnline;
                                    const subscriptionFields = buildSubscriptionFields(effectiveIsOwner, userData);
                                    const resolvedPaymentReference =
                                        userData.paymentReference || buildPaymentReference(user.uid);
                                    const effectiveTier = effectiveIsOwner
                                        ? 'owner'
                                        : userData.tier || 'standard';
                                    const expired = checkSubscriptionExpiry(
                                        userData.subscriptionExpiry,
                                        effectiveIsOwner || matchesOwnerIdentity
                                    );
                                    setSubscriptionExpired(expired);

                                    const PROTECTED_MUTATION_KEYS = [
                                        'role',
                                        'isSuperAdmin',
                                        'isOwner',
                                        'tier',
                                        'subscriptionStatus',
                                        'subscriptionExpiry',
                                    ];
                                    const userPatch = {};
                                    Object.entries(subscriptionFields).forEach(([key, value]) => {
                                        if (userData[key] !== value) {
                                            if (effectiveIsOwner || !PROTECTED_MUTATION_KEYS.includes(key)) {
                                                userPatch[key] = value;
                                            }
                                        }
                                    });

                                    if (userData.paymentReference !== resolvedPaymentReference) {
                                        userPatch.paymentReference = resolvedPaymentReference;
                                    }

                                    // Only run normalization writes when online & reading fresh server state
                                    if (!fromCache && currentlyOnline && Object.keys(userPatch).length > 0) {
                                        try {
                                            await updateDoc(doc(dbInstance, 'users', user.uid), userPatch);
                                        } catch (e) {
                                            console.warn('Could not normalize subscriber fields:', e);
                                        }
                                    }

                                    let effectiveGrades =
                                        effectiveIsOwner || matchesOwnerIdentity
                                            ? [7, 8, 9, 10, 11, 12]
                                            : userData.subscribedGrades || [];
                                    if (!effectiveIsOwner && !expired) {
                                        const upgraded = getAutoUpgradedGrades(effectiveGrades);
                                        if (upgraded) {
                                            effectiveGrades = upgraded;
                                            if (!fromCache && currentlyOnline) {
                                                try {
                                                    await updateDoc(doc(dbInstance, 'users', user.uid), {
                                                        subscribedGrades: upgraded,
                                                    });
                                                } catch (e) {
                                                    console.warn('Could not auto-upgrade grades:', e);
                                                }
                                            }
                                        }
                                    }

                                    setCurrentUser({
                                        ...userData,
                                        uid: user.uid,
                                        email: user.email || `anon_${user.uid}@explore.fundile.com`,
                                        emailVerified: user.emailVerified,
                                        isAnonymous: user.isAnonymous,
                                        isOwner: effectiveIsOwner,
                                        isSuperAdmin: effectiveIsOwner,
                                        isOfflineSession: !currentlyOnline || fromCache,
                                        offlinePrivilegedLock: !currentlyOnline,
                                        tier: effectiveTier,
                                        subscriptionExpired: expired,
                                        paymentReference: resolvedPaymentReference,
                                        ...subscriptionFields,
                                        paymentStatus: subscriptionFields.paymentStatus,
                                        subscriptionStatus: subscriptionFields.subscriptionStatus,
                                        subscribedGrades: effectiveGrades,
                                        subscribedSubjects:
                                            effectiveIsOwner || matchesOwnerIdentity
                                                ? ['all']
                                                : userData.subscribedSubjects || [],
                                    });
                                    setUserRole(userData.role || 'student');
                                    setAuthLoading(false);
                                } else if (!currentlyOnline || fromCache) {
                                    // Offline or waiting on initial IndexedDB miss: hydrate from verified UID snapshot
                                    // so signed-in PWA users never get kicked back to <AuthScreen /> offline!
                                    const cached = readVerifiedProfileSnapshot(user.uid);
                                    if (cached || !currentlyOnline) {
                                        hydrateFromVerifiedFallback(user);
                                    }
                                } else if (user.isAnonymous) {
                                    const anonUserData = {
                                        email: null,
                                        role: 'student',
                                        isAnonymous: true,
                                        createdAt: new Date(),
                                        curriculum: 'National Curriculum',
                                        grade: '10',
                                        tier: 'standard',
                                        subscribedGrades: [10],
                                        subscribedSubjects: ['all'],
                                        paymentReference: buildPaymentReference(user.uid),
                                        subscriptionExpiry: null,
                                        isOwner: false,
                                        ...buildSubscriptionFields(false),
                                    };
                                    await setDoc(doc(dbInstance, 'users', user.uid), anonUserData);
                                }
                            } catch (docErr) {
                                console.error('Error in user onSnapshot listener:', docErr);
                                if (!isBrowserOnline()) {
                                    hydrateFromVerifiedFallback(user);
                                } else {
                                    setAuthLoading(false);
                                }
                            }
                        },
                        (snapErr) => {
                            console.error('User document snapshot error:', snapErr);
                            if (user) {
                                hydrateFromVerifiedFallback(user);
                            } else {
                                setAuthLoading(false);
                            }
                        }
                    );
                } else {
                    setCurrentUser(null);
                    setUserRole(null);
                    setAuthLoading(false);
                }
            });

            return () => {
                if (unsubUserDoc) unsubUserDoc();
                unsubscribe();
            };
        } catch (error) {
            console.error('Firebase initialization error:', error);
            setAuthLoading(false);
            return undefined;
        }
    }, []);

    // Keep currentUser.isOfflineSession & Super Admin online gate synchronized on connectivity transitions.
    // SECURITY INVARIANT: Tokenless offline_vault sessions NEVER drop offlinePrivilegedLock upon Wi-Fi reconnect.
    useEffect(() => {
        setCurrentUser((prev) => {
            if (!prev) return prev;
            const lacksLiveFirebaseToken = prev.authSource === 'offline_vault' || !auth?.currentUser;
            if (isOffline || lacksLiveFirebaseToken) {
                return {
                    ...prev,
                    isOwner: false,
                    isSuperAdmin: false,
                    isOfflineSession: true,
                    offlinePrivilegedLock: true,
                };
            }
            return {
                ...prev,
                isOfflineSession: false,
                offlinePrivilegedLock: false,
            };
        });
    }, [isOffline, auth]);

    const signUp = async (email, password, role = 'student') => {
        if (!auth || !db) {
            return { success: false, error: 'Firebase services not available' };
        }
        if (!isBrowserOnline()) {
            return { success: false, error: 'Account registration requires an internet connection.' };
        }

        try {
            const userCredential = await createUserWithEmailAndPassword(auth, email, password);
            const user = userCredential.user;

            const userData = {
                email: user.email,
                role,
                createdAt: new Date(),
                curriculum: null,
                grade: null,
                tier: 'standard',
                subscribedGrades: [],
                subscribedSubjects: [],
                paymentReference: buildPaymentReference(user.uid),
                subscriptionExpiry: null,
                isOwner: false,
                ...buildSubscriptionFields(false),
            };
            await setDoc(doc(db, 'users', user.uid), userData, { merge: true });
            saveVerifiedProfileSnapshot(user.uid, userData);

            return { success: true, user: { uid: user.uid, email: user.email, ...userData } };
        } catch (error) {
            console.error('Sign up error:', error);
            return { success: false, error: error.message };
        }
    };

    const tryOfflineVaultSignIn = async (email, password) => {
        const res = await verifyOfflineAuthVault(email, password);
        if (!res.ok) {
            if (res.reason === 'browser_requires_online') {
                return {
                    success: false,
                    code: 'auth/browser-requires-online',
                    error: 'Web browser sign-in requires an internet connection. Install the Fundile App to stay signed in offline.',
                };
            }
            if (res.reason === 'owner_requires_online') {
                return {
                    success: false,
                    code: 'auth/owner-requires-online',
                    error: 'Platform Owner / Super Admin accounts strictly require a live online connection.',
                };
            }
            if (res.reason === 'expired') {
                return {
                    success: false,
                    code: 'auth/offline-lease-expired',
                    error: 'Your 14-day offline security lease has expired. Connect briefly to the internet to refresh your sign-in.',
                };
            }
            // Uniform non-enumerating error prevents account discovery on shared school PCs
            return {
                success: false,
                code: 'auth/offline-auth-failed',
                error: 'Unable to sign in offline. Check your email and password, or connect to the internet if signing in on this device for the first time.',
            };
        }

        const profile = res.profile;
        const subscriptionFields = buildSubscriptionFields(false, profile);
        const expired = checkSubscriptionExpiry(profile.subscriptionExpiry, false);
        const resolvedPaymentReference = profile.paymentReference || buildPaymentReference(profile.uid);

        const offlineUser = {
            ...profile,
            isOwner: false,
            isSuperAdmin: false,
            isOfflineSession: true,
            offlinePrivilegedLock: true,
            authSource: 'offline_vault',
            subscriptionExpired: expired,
            paymentReference: resolvedPaymentReference,
            ...subscriptionFields,
        };

        // POPIA Sec 35: Do NOT call saveVerifiedProfileSnapshot here — keep decrypted PII strictly in RAM!
        setSubscriptionExpired(expired);
        setCurrentUser(offlineUser);
        setUserRole(offlineUser.role || 'student');
        setAuthLoading(false);
        return { success: true, user: offlineUser, isOfflineVault: true };
    };

    const signIn = async (email, password) => {
        if (!auth || !db) {
            return { success: false, error: 'Firebase services not available' };
        }
        const normalizedEmail = String(email || '').trim().toLowerCase();
        if (!isBrowserOnline()) {
            return tryOfflineVaultSignIn(normalizedEmail, password);
        }

        try {
            const userCredential = await signInWithEmailAndPassword(auth, normalizedEmail, password);
            const user = userCredential.user;
            // Enroll encrypted PBKDF2/AES-GCM v2 offline vault asynchronously (preserving authentic emailVerified & blocking banned users)
            getDoc(doc(db, 'users', user.uid))
                .then((snap) => {
                    const data = snap.exists() ? snap.data() : readVerifiedProfileSnapshot(user.uid) || {};
                    if (data?.accountStatus === 'blocked' || data?.isDeleted) {
                        return purgeOfflineAuthVault(normalizedEmail);
                    }
                    return enrollOfflineAuthVault(normalizedEmail, password, user.uid, {
                        ...data,
                        emailVerified: Boolean(user.emailVerified),
                    });
                })
                .catch(() => {
                    const cached = readVerifiedProfileSnapshot(user.uid) || {};
                    return enrollOfflineAuthVault(normalizedEmail, password, user.uid, {
                        ...cached,
                        emailVerified: Boolean(user.emailVerified),
                    });
                });
            return { success: true, user };
        } catch (error) {
            if (error?.code === 'auth/network-request-failed' || !isBrowserOnline()) {
                return tryOfflineVaultSignIn(normalizedEmail, password);
            }
            console.error('Sign in error:', error);
            return { success: false, code: error?.code, error: error.message };
        }
    };

    const signInAsAnonymous = async () => {
        if (!auth || !db) {
            return { success: false, error: 'Firebase services not available' };
        }

        try {
            const userCredential = await signInAnonymously(auth);
            const user = userCredential.user;

            const userDoc = await getDoc(doc(db, 'users', user.uid));
            if (!userDoc.exists()) {
                const userData = {
                    email: `anon_${user.uid}@explore.fundile.com`,
                    role: 'student',
                    createdAt: new Date(),
                    tier: 'standard',
                    subscribedGrades: [],
                    subscribedSubjects: [],
                    isAnonymous: true,
                    exploreQuestionsUsed: 0,
                    paymentReference: buildPaymentReference(user.uid),
                    subscriptionExpiry: null,
                    isOwner: false,
                    ...buildSubscriptionFields(false),
                };
                await setDoc(doc(db, 'users', user.uid), userData, { merge: true });
                saveVerifiedProfileSnapshot(user.uid, userData);
            }

            return { success: true, user: userCredential.user };
        } catch (error) {
            console.error('Anon sign in error:', error);
            return { success: false, error: error.message };
        }
    };

    const refreshCurrentUser = async () => {
        if (!auth || !db || !auth.currentUser) {
            return { success: false, error: 'No authenticated user found' };
        }

        try {
            const user = auth.currentUser;
            const currentlyOnline = isBrowserOnline();
            if (currentlyOnline) {
                await user.reload();
            }

            let verifiedOnlineOwner = false;
            if (currentlyOnline && OWNER_EMAILS.includes(user.email) && user.emailVerified === true) {
                const token = await user.getIdToken();
                verifiedOnlineOwner = Boolean(token);
            }

            const userDoc = await getDoc(doc(db, 'users', user.uid));
            const userData = userDoc.exists()
                ? userDoc.data()
                : readVerifiedProfileSnapshot(user.uid) || {};
            if (userDoc.exists()) {
                saveVerifiedProfileSnapshot(user.uid, userData);
            }

            const subscriptionFields = buildSubscriptionFields(verifiedOnlineOwner, userData);
            const resolvedPaymentReference = userData.paymentReference || buildPaymentReference(user.uid);
            const expired = checkSubscriptionExpiry(userData.subscriptionExpiry, verifiedOnlineOwner);
            const effectiveTier = verifiedOnlineOwner ? 'owner' : userData.tier || 'standard';
            const effectiveGrades = verifiedOnlineOwner
                ? [7, 8, 9, 10, 11, 12]
                : userData.subscribedGrades || [];
            const effectiveSubjects = verifiedOnlineOwner
                ? ['all']
                : userData.subscribedSubjects || [];

            setSubscriptionExpired(expired);
            setCurrentUser({
                ...userData,
                uid: user.uid,
                email: user.email || `anon_${user.uid}@explore.fundile.com`,
                emailVerified: user.emailVerified,
                isAnonymous: user.isAnonymous,
                isOwner: verifiedOnlineOwner,
                isSuperAdmin: verifiedOnlineOwner,
                isOfflineSession: !currentlyOnline,
                offlinePrivilegedLock: !currentlyOnline,
                tier: effectiveTier,
                subscriptionExpired: expired,
                subscribedGrades: effectiveGrades,
                subscribedSubjects: effectiveSubjects,
                paymentReference: resolvedPaymentReference,
                ...subscriptionFields,
                paymentStatus: subscriptionFields.paymentStatus,
                subscriptionStatus: subscriptionFields.subscriptionStatus,
            });
            setUserRole(userData.role || 'student');

            return { success: true, user };
        } catch (error) {
            console.error('Refresh current user error:', error);
            return { success: false, error: error.message };
        }
    };

    const handleLogout = async () => {
        const uid = auth?.currentUser?.uid || currentUser?.uid;
        if (uid) {
            clearVerifiedProfileSnapshot(uid);
        }
        // Clear any lingering verified-profile snapshots while preserving AES-GCM offline auth vaults
        if (typeof window !== 'undefined' && window.localStorage) {
            try {
                for (let i = window.localStorage.length - 1; i >= 0; i -= 1) {
                    const k = window.localStorage.key(i);
                    if (k && k.startsWith(VERIFIED_PROFILE_PREFIX)) {
                        window.localStorage.removeItem(k);
                    }
                }
            } catch {
                // Ignore storage errors
            }
        }

        // Immediately clear React auth state so logout is instant both online and offline
        setCurrentUser(null);
        setUserRole(null);
        setSubscriptionExpired(false);
        setAuthLoading(false);

        if (auth) {
            try {
                await Promise.race([
                    signOut(auth),
                    new Promise((resolve) => setTimeout(resolve, 2500)),
                ]);
            } catch (error) {
                console.warn('Firebase signOut completed with offline warning:', error);
            }
        }

        return { success: true };
    };

    return {
        auth,
        db,
        storage,
        isOffline,
        handleLogout,
        authService: { signUp, signIn, signInAsAnonymous, handleLogout },
        dbService: db,
        currentUser,
        authLoading,
        userRole,
        subscriptionExpired,
        setCurrentUser,
        setUserRole,
        refreshCurrentUser,
    };
};
