import React, { useEffect, useRef } from 'react';
import {
  User,
  Smartphone,
  Sparkles,
  Users,
  LogOut,
  ShieldCheck,
} from 'lucide-react';

export function formatRoleSubtitle(currentUser) {
  if (!currentUser) return 'Account';
  if (currentUser.isOwner || currentUser.isSuperAdmin || currentUser.role === 'admin') {
    return 'Platform Owner';
  }
  const r = String(currentUser.role || 'student').toLowerCase();
  if (r === 'teacher') return 'Educator';
  if (r === 'parent') return 'Parent / Guardian';
  if (r === 'school' || r === 'school_admin' || r === 'principal') return 'School Admin';
  const gr = currentUser.grade ? ` · Gr ${currentUser.grade}` : '';
  return `Learner${gr}`;
}

export default function AccountMenuPopover({
  isOpen,
  onClose,
  currentUser,
  isStandalone,
  onOpenProfile,
  onOpenInstall,
  onOpenArchetypeWorkbench,
  onOpenPersonaSwitcher,
  onRequestLogout,
}) {
  const popRef = useRef(null);

  useEffect(() => {
    if (!isOpen) return;
    const handleOutside = (e) => {
      if (popRef.current && !popRef.current.contains(e.target)) {
        onClose?.();
      }
    };
    const handleEsc = (e) => {
      if (e.key === 'Escape') onClose?.();
    };
    document.addEventListener('mousedown', handleOutside);
    window.addEventListener('keydown', handleEsc);
    return () => {
      document.removeEventListener('mousedown', handleOutside);
      window.removeEventListener('keydown', handleEsc);
    };
  }, [isOpen, onClose]);

  if (!isOpen || !currentUser) return null;

  const isPrivileged = Boolean(currentUser.isOwner || currentUser.isSuperAdmin);
  const displayName = currentUser.name || currentUser.displayName || currentUser.email || 'Account';
  const roleLabel = formatRoleSubtitle(currentUser);

  return (
    <div
      ref={popRef}
      data-testid="account-menu-popover"
      role="menu"
      className="absolute right-0 top-12 w-68 bg-white rounded-2xl shadow-xl border border-slate-200/90 py-2 z-50 text-slate-800 font-sans animate-in fade-in duration-150"
    >
      {/* Identity Header */}
      <div className="px-4 py-2.5 border-b border-slate-100">
        <div className="text-sm font-semibold text-slate-900 truncate">{displayName}</div>
        <div className="flex items-center gap-1.5 mt-0.5">
          <span className="inline-flex items-center gap-1 text-[11px] font-medium text-[#13519C] bg-blue-50 border border-blue-100 px-2 py-0.5 rounded-md">
            {isPrivileged && <ShieldCheck className="w-3 h-3" />}
            <span>{roleLabel}</span>
          </span>
        </div>
        {currentUser.email && (
          <div className="text-[11px] text-slate-400 truncate mt-1 font-mono">
            {currentUser.email}
          </div>
        )}
      </div>

      {/* Standard Account Actions */}
      <div className="py-1">
        <button
          type="button"
          data-testid="btn-menu-open-profile"
          onClick={() => {
            onClose?.();
            onOpenProfile?.();
          }}
          className="w-full px-4 py-2 text-left text-xs font-medium text-slate-700 hover:bg-slate-50 hover:text-slate-950 flex items-center gap-2.5 transition cursor-pointer"
        >
          <User className="w-4 h-4 text-slate-500" />
          <span>Profile &amp; Account Settings</span>
        </button>

        {!isStandalone && (
          <button
            type="button"
            data-testid="btn-menu-install-app"
            onClick={() => {
              onClose?.();
              onOpenInstall?.();
            }}
            className="w-full px-4 py-2 text-left text-xs font-medium text-slate-700 hover:bg-slate-50 hover:text-slate-950 flex items-center gap-2.5 transition cursor-pointer"
          >
            <Smartphone className="w-4 h-4 text-slate-500" />
            <span>Install Desktop or Mobile App</span>
          </button>
        )}
      </div>

      {/* Super Admin Oversight Tools */}
      {isPrivileged && (onOpenArchetypeWorkbench || onOpenPersonaSwitcher) && (
        <div className="py-1 border-t border-slate-100">
          <div className="px-4 py-1 text-[10px] font-semibold uppercase tracking-wider text-slate-400">
            Platform Oversight
          </div>
          {onOpenArchetypeWorkbench && (
            <button
              type="button"
              data-testid="btn-header-archetype-workbench"
              onClick={() => {
                onClose?.();
                onOpenArchetypeWorkbench();
              }}
              className="w-full px-4 py-2 text-left text-xs font-medium text-slate-700 hover:bg-slate-50 hover:text-[#13519C] flex items-center gap-2.5 transition cursor-pointer"
            >
              <Sparkles className="w-4 h-4 text-[#13519C]" />
              <span>Archetype &amp; Diagram Workbench</span>
            </button>
          )}
          {onOpenPersonaSwitcher && (
            <button
              type="button"
              data-testid="btn-menu-persona-switcher"
              onClick={() => {
                onClose?.();
                onOpenPersonaSwitcher();
              }}
              className="w-full px-4 py-2 text-left text-xs font-medium text-slate-700 hover:bg-slate-50 hover:text-[#13519C] flex items-center gap-2.5 transition cursor-pointer"
            >
              <Users className="w-4 h-4 text-slate-500" />
              <span>Mock School Sandbox</span>
            </button>
          )}
        </div>
      )}

      {/* Sign Out */}
      <div className="pt-1 border-t border-slate-100">
        <button
          type="button"
          data-testid="btn-menu-sign-out"
          onClick={() => {
            onClose?.();
            onRequestLogout?.();
          }}
          className="w-full px-4 py-2 text-left text-xs font-medium text-rose-600 hover:bg-rose-50 flex items-center gap-2.5 transition cursor-pointer"
        >
          <LogOut className="w-4 h-4" />
          <span>Sign Out</span>
        </button>
      </div>
    </div>
  );
}
