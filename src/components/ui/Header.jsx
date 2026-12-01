import React, { useState, useMemo } from 'react';
import { Bell, LogOut, X, ChevronDown, Mail, CheckCircle2 } from 'lucide-react';
import { getAuth, sendEmailVerification } from 'firebase/auth';
import FundileLogo from './FundileLogo';
import InstallAppModal from './InstallAppModal';
import UserProfileModal from '../profile/UserProfileModal';
import MessageBoardModal from '../notifications/MessageBoardModal';
import OfflineStatusBadge from '../navigation/OfflineStatusBadge';
import AccountMenuPopover, { formatRoleSubtitle } from './AccountMenuPopover';
import studentStore from '../../services/studentStore';
import { isStandaloneApp } from '../../hooks/useCoreState';

const isSubscriptionExpired = (expiryValue) => {
  if (!expiryValue) return true;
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

const Header = ({
  currentUser,
  onLogout,
  onMarkAllNotificationsRead,
  onMarkNotificationRead,
  studentNotifications = [],
  superAdminMode,
  setSuperAdminMode,
  superAdminTier,
  setSuperAdminTier,
  onStartTrial,
  onNavigateToSubscription,
  onNavigateHome,
  onOpenPersonaSwitcher = null,
  onOpenArchetypeWorkbench = null,
}) => {
  const [showAccountMenu, setShowAccountMenu] = useState(false);
  const [showLogoutConfirm, setShowLogoutConfirm] = useState(false);
  const [showInstallModal, setShowInstallModal] = useState(false);
  const [showProfileModal, setShowProfileModal] = useState(false);
  const [showMessageBoard, setShowMessageBoard] = useState(false);
  const [resendingEmail, setResendingEmail] = useState(false);
  const [emailResentSuccess, setEmailResentSuccess] = useState(false);
  const [isGraceBannerDismissed, setIsGraceBannerDismissed] = useState(false);

  const showVerificationGraceBanner = Boolean(
    currentUser &&
    !currentUser.emailVerified &&
    !currentUser.isSuperAdmin &&
    !currentUser.isOwner &&
    !isGraceBannerDismissed
  );

  const handleResendVerification = async () => {
    try {
      setResendingEmail(true);
      const auth = getAuth();
      if (auth.currentUser) {
        await sendEmailVerification(auth.currentUser);
        setEmailResentSuccess(true);
        setTimeout(() => setEmailResentSuccess(false), 5000);
      }
    } catch {
      // Ignore transient network failures
    } finally {
      setResendingEmail(false);
    }
  };

  const unreadMessageCount = useMemo(() => {
    try {
      return (studentStore.getValidMessages() || []).filter((m) => !m.isRead).length;
    } catch {
      return 0;
    }
  }, [showMessageBoard]);
  const unreadNotificationCount = (studentNotifications || []).filter((n) => !n.isRead).length;
  const unreadCount = unreadNotificationCount + unreadMessageCount;

  const handleOpenMessageBoard = () => {
    setShowMessageBoard(true);
    if (typeof onMarkAllNotificationsRead === 'function') {
      onMarkAllNotificationsRead();
    }
  };

  const isStandalone = isStandaloneApp();
  const hasActiveSubscription = Boolean(
    currentUser?.isSuperAdmin ||
    currentUser?.isOwner ||
    currentUser?.subscriptionStatus === 'active' ||
    currentUser?.paymentStatus === 'approved' ||
    currentUser?.trialActive ||
    (currentUser?.subscriptionExpiry && !isSubscriptionExpired(currentUser.subscriptionExpiry))
  );

  const isTrialUser = Boolean(
    !currentUser?.isSuperAdmin &&
    !currentUser?.isOwner &&
    (currentUser?.paymentStatus === 'trial_active' ||
      currentUser?.onboardingPlan === 'free_trial' ||
      (currentUser?.subscriptionExpiry && !isSubscriptionExpired(currentUser.subscriptionExpiry) && currentUser?.paymentStatus !== 'approved'))
  );

  const trialDaysLeft = useMemo(() => {
    if (!currentUser?.subscriptionExpiry) return 0;
    const expiry = currentUser.subscriptionExpiry?.toDate ? currentUser.subscriptionExpiry.toDate() : new Date(currentUser.subscriptionExpiry);
    const diff = expiry.getTime() - Date.now();
    return Math.max(0, Math.ceil(diff / (1000 * 60 * 60 * 24)));
  }, [currentUser?.subscriptionExpiry]);

  const handleTrialClick = () => {
    if (typeof onStartTrial === 'function') {
      onStartTrial();
    } else if (typeof onNavigateToSubscription === 'function') {
      onNavigateToSubscription();
    }
  };

  const userPhoto = currentUser?.photoURL || (typeof window !== 'undefined' ? localStorage.getItem('fundile_user_photoURL') : null);
  const userInitials = (currentUser?.name || currentUser?.displayName || 'FL')
    .split(' ')
    .filter(Boolean)
    .map((n) => n[0])
    .slice(0, 2)
    .join('')
    .toUpperCase();
  const cleanName = (currentUser?.name || currentUser?.displayName || 'Account').split('@')[0];
  const roleSubtitle = formatRoleSubtitle(currentUser);

  return (
    <header
      data-testid="sota-global-header"
      className="bg-[#13519C] border-b border-white/10 sticky top-0 z-50 w-full font-sans pt-[env(safe-area-inset-top)]"
    >
      <div className="w-full px-3 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-13 sm:h-14">
          {/* Left: Clean Brand Wordmark */}
          <div className="flex items-center shrink-0">
            {!isStandalone && typeof onNavigateHome === 'function' ? (
              <button
                type="button"
                onClick={onNavigateHome}
                className="cursor-pointer focus:outline-hidden transition hover:opacity-90 text-left"
                title="Fundile Home"
              >
                <FundileLogo className="h-8 w-auto sm:h-9 text-white" wordmarkColor="white" />
              </button>
            ) : (
              <FundileLogo className="h-8 w-auto sm:h-9 text-white" wordmarkColor="white" />
            )}
          </div>

          {/* Right: Max 4 Calm Controls (1 Status Chip + Bell + Unified Account Menu + Sign Out) */}
          <div className="flex items-center gap-2 sm:gap-2.5">
            {isTrialUser && trialDaysLeft > 0 && (
              <button
                type="button"
                onClick={() => typeof onNavigateToSubscription === 'function' && onNavigateToSubscription()}
                className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-white/10 hover:bg-white/15 border border-white/20 text-white text-xs font-medium cursor-pointer transition shrink-0 font-mono tabular-nums"
              >
                <span className={`w-1.5 h-1.5 rounded-full ${trialDaysLeft <= 3 ? 'bg-[#FF9100]' : 'bg-emerald-300'}`} />
                <span>Trial · {trialDaysLeft}d</span>
              </button>
            )}

            {isTrialUser && trialDaysLeft === 0 && (
              <button
                type="button"
                onClick={() => typeof onNavigateToSubscription === 'function' && onNavigateToSubscription()}
                className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-[#FF9100] hover:brightness-95 text-white text-xs font-semibold cursor-pointer transition shrink-0"
              >
                <span>Activate Pass</span>
              </button>
            )}

            {!hasActiveSubscription && !isTrialUser && (
              <button
                type="button"
                onClick={handleTrialClick}
                className="inline-flex items-center px-3 py-1.5 rounded-lg bg-[#FF9100] hover:brightness-95 text-white text-xs font-semibold transition cursor-pointer shrink-0"
              >
                <span>Start Free Trial</span>
              </button>
            )}

            <OfflineStatusBadge />

            {currentUser && (
              <>
                <button
                  type="button"
                  data-testid="btn-notifications-bell"
                  onClick={handleOpenMessageBoard}
                  className="h-9 w-9 flex items-center justify-center rounded-lg hover:bg-white/10 text-white/90 hover:text-white relative transition cursor-pointer"
                  title="Notifications & Messages"
                >
                  <Bell className="h-4 w-4" />
                  {unreadCount > 0 && (
                    <span className="absolute top-1 right-1 flex min-h-4 min-w-4 items-center justify-center rounded-full bg-[#FF9100] px-1 text-[10px] font-bold font-mono tabular-nums text-white">
                      {unreadCount > 9 ? '9+' : unreadCount}
                    </span>
                  )}
                </button>

                {/* Unified SOTA Account Pill + Popover */}
                <div className="relative">
                  <button
                    type="button"
                    data-testid="btn-user-profile"
                    onClick={() => setShowAccountMenu((v) => !v)}
                    className="inline-flex items-center gap-2 pl-1.5 pr-2.5 py-1 rounded-full bg-white/10 hover:bg-white/15 border border-white/15 text-white transition cursor-pointer"
                    title="Account & Settings"
                  >
                    <span className="h-7 w-7 rounded-full overflow-hidden flex items-center justify-center bg-white/20 text-white font-semibold text-xs shrink-0">
                      {userPhoto ? (
                        <img src={userPhoto} alt={cleanName} className="h-full w-full object-cover" />
                      ) : (
                        <span>{userInitials}</span>
                      )}
                    </span>
                    <span className="hidden md:flex flex-col items-start leading-tight text-left max-w-[140px]">
                      <span data-testid="header-account-name" className="text-xs font-medium text-white truncate w-full">
                        {cleanName}
                      </span>
                      <span data-testid="header-account-role" className="text-[10px] text-blue-100/85 truncate w-full">
                        {roleSubtitle}
                      </span>
                    </span>
                    <ChevronDown className="w-3.5 h-3.5 text-blue-100/80" />
                  </button>

                  <AccountMenuPopover
                    isOpen={showAccountMenu}
                    onClose={() => setShowAccountMenu(false)}
                    currentUser={currentUser}
                    isStandalone={isStandalone}
                    onOpenProfile={() => setShowProfileModal(true)}
                    onOpenInstall={() => setShowInstallModal(true)}
                    onOpenArchetypeWorkbench={onOpenArchetypeWorkbench}
                    onOpenPersonaSwitcher={onOpenPersonaSwitcher}
                    onRequestLogout={() => setShowLogoutConfirm(true)}
                  />
                </div>

                <button
                  type="button"
                  data-testid="btn-open-logout-modal"
                  onClick={() => setShowLogoutConfirm(true)}
                  className="h-9 w-9 flex items-center justify-center hover:bg-white/10 text-white/80 hover:text-white rounded-lg transition cursor-pointer"
                  title="Sign Out"
                >
                  <LogOut className="h-4 w-4" />
                </button>
              </>
            )}
          </div>
        </div>
      </div>

      {/* 48-Hour Email Verification Grace Banner (Vector Iconography, Zero Emojis) */}
      {showVerificationGraceBanner && (
        <div className="bg-amber-50 text-amber-950 px-4 py-1.5 text-xs font-medium border-t border-amber-200 flex items-center justify-between gap-3">
          <div className="flex items-center gap-2 overflow-hidden">
            <Mail className="w-3.5 h-3.5 text-amber-700 shrink-0" />
            <span className="truncate">
              Verification link sent to <strong className="font-semibold">{currentUser.email}</strong> (48-hour access active).
            </span>
          </div>
          <div className="flex items-center gap-2 shrink-0">
            {emailResentSuccess ? (
              <span className="inline-flex items-center gap-1 text-emerald-800 font-semibold text-[11px]">
                <CheckCircle2 className="w-3.5 h-3.5" />
                <span>Sent</span>
              </span>
            ) : (
              <button
                type="button"
                onClick={handleResendVerification}
                disabled={resendingEmail}
                className="bg-amber-900 hover:bg-amber-950 text-white px-2.5 py-0.5 rounded-md font-semibold text-[11px] transition cursor-pointer disabled:opacity-50"
              >
                {resendingEmail ? 'Sending...' : 'Resend'}
              </button>
            )}
            <button
              type="button"
              onClick={() => setIsGraceBannerDismissed(true)}
              className="text-amber-700 hover:text-amber-950 p-0.5 cursor-pointer"
              title="Dismiss"
            >
              <X className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      )}

      {/* Logout Confirmation Modal */}
      {showLogoutConfirm && (
        <div className="fixed inset-0 bg-slate-950/50 flex items-center justify-center z-[100] px-4">
          <div className="bg-white rounded-2xl p-6 max-w-sm w-full shadow-xl border border-slate-200">
            <h3 className="text-lg font-bold text-slate-900 mb-1.5">Sign Out</h3>
            <p className="text-sm text-slate-600 mb-5">
              Sign out and clear local session data from this device?
            </p>
            <div className="flex justify-end gap-2.5">
              <button
                type="button"
                onClick={() => setShowLogoutConfirm(false)}
                className="px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-100 rounded-xl transition cursor-pointer"
              >
                Cancel
              </button>
              <button
                type="button"
                data-testid="btn-confirm-logout"
                onClick={() => {
                  setShowLogoutConfirm(false);
                  if (onLogout) onLogout();
                }}
                className="px-4 py-2 bg-rose-600 text-white text-xs font-semibold hover:bg-rose-700 rounded-xl transition cursor-pointer"
              >
                Sign Out
              </button>
            </div>
          </div>
        </div>
      )}

      <InstallAppModal isOpen={showInstallModal} onClose={() => setShowInstallModal(false)} />

      <UserProfileModal
        isOpen={showProfileModal}
        onClose={() => setShowProfileModal(false)}
        currentUser={currentUser}
        onLogout={onLogout}
        superAdminMode={superAdminMode}
        setSuperAdminMode={setSuperAdminMode}
        superAdminTier={superAdminTier}
        setSuperAdminTier={setSuperAdminTier}
        onOpenPersonaSwitcher={onOpenPersonaSwitcher}
        onOpenArchetypeWorkbench={onOpenArchetypeWorkbench}
        onSelectGrade={(g) => studentStore.setGrade(g)}
      />

      {showMessageBoard && (
        <MessageBoardModal
          isOpen={showMessageBoard}
          currentUser={currentUser}
          systemNotifications={studentNotifications}
          onMarkAllNotificationsRead={onMarkAllNotificationsRead}
          onMarkNotificationRead={onMarkNotificationRead}
          onClose={() => setShowMessageBoard(false)}
        />
      )}
    </header>
  );
};

export default Header;
