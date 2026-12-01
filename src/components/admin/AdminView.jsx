import React, { useState, useEffect } from 'react';
import { ShieldAlert } from 'lucide-react';
import { AdminDashboard, PendingPayments, UserManagement, InterestSubmissions } from '../forms/AdminForms';
import SchoolAdminView from './SchoolAdminView';
import SuperAdminArchetypeWorkbench from './SuperAdminArchetypeWorkbench';
import SuperAdminIssueReportsView from './SuperAdminIssueReportsView';
import SuperAdminAcademicCalendarView from './SuperAdminAcademicCalendarView';
import {
  SystemAnalyticsView,
  ContentManagementView,
  CompetitionSetupView,
  SystemSettingsView,
  SecurityAccessView,
} from './SuperAdminPanels';

const AdminView = ({ view, setView, db, currentUser }) => {
  const canManageSubscribers = Boolean(currentUser?.isOwner || currentUser?.isSuperAdmin);
  const isOfflineLocked = Boolean(currentUser?.offlinePrivilegedLock);
  const [replayTarget, setReplayTarget] = useState(null);

  useEffect(() => {
    console.log('[AdminView] Current view state:', view);
  }, [view]);

  const handleNavigateDashboard = () => {
    setReplayTarget(null);
    setView('dashboard');
  };

  const handleSelectView = (key) => {
    if (key !== 'archetypeIteration' && key !== 'archetype_iteration') {
      setReplayTarget(null);
    }
    setView(key);
  };

  const handleReplayReportedSeed = (target) => {
    setReplayTarget(target);
    setView('archetypeIteration');
  };

  const renderAdminContent = () => {
    switch (view) {
      case 'user_management':
      case 'userManagement':
        return <UserManagement currentUser={currentUser} db={db} onBack={handleNavigateDashboard} mode="general" />;
      case 'subscriberManagement':
        if (!canManageSubscribers) {
          return <AdminDashboard setView={setView} onSelect={handleSelectView} currentUser={currentUser} db={db} />;
        }
        return <UserManagement currentUser={currentUser} db={db} onBack={handleNavigateDashboard} mode="subscriber" />;
      case 'class_management':
      case 'classManagement':
      case 'schoolAdmin':
        return <SchoolAdminView currentUser={currentUser} db={db} onBack={handleNavigateDashboard} />;
      case 'archetypeIteration':
      case 'archetype_iteration':
        return (
          <SuperAdminArchetypeWorkbench
            currentUser={currentUser}
            onBack={handleNavigateDashboard}
            initialTab="iteration"
            initialReplayTarget={replayTarget}
            onClearReplayTarget={() => setReplayTarget(null)}
          />
        );
      case 'archetypeVetting':
      case 'archetype_vetting':
        return <SuperAdminArchetypeWorkbench currentUser={currentUser} onBack={handleNavigateDashboard} initialTab="diagrams" />;
      case 'issueReports':
      case 'questionIssues':
        if (!canManageSubscribers) {
          return <AdminDashboard setView={setView} onSelect={handleSelectView} currentUser={currentUser} db={db} />;
        }
        return (
          <SuperAdminIssueReportsView
            currentUser={currentUser}
            db={db}
            onBack={handleNavigateDashboard}
            onReplaySeed={handleReplayReportedSeed}
          />
        );
      case 'systemAnalytics':
        return <SystemAnalyticsView onBack={handleNavigateDashboard} />;
      case 'contentManagement':
        return <ContentManagementView onBack={handleNavigateDashboard} />;
      case 'competitionSetup':
        return <CompetitionSetupView onBack={handleNavigateDashboard} />;
      case 'academicCalendar':
      case 'academic_calendar':
        if (!canManageSubscribers) {
          return <AdminDashboard setView={setView} onSelect={handleSelectView} currentUser={currentUser} db={db} />;
        }
        return (
          <SuperAdminAcademicCalendarView
            currentUser={currentUser}
            db={db}
            onBack={handleNavigateDashboard}
          />
        );
      case 'systemSettings':
        return <SystemSettingsView onBack={handleNavigateDashboard} onOpenAcademicCalendar={() => handleSelectView('academicCalendar')} />;
      case 'securityAccess':
        return <SecurityAccessView onBack={handleNavigateDashboard} />;
      case 'eftApprovals':
        if (!canManageSubscribers) {
          return <AdminDashboard setView={setView} onSelect={handleSelectView} currentUser={currentUser} db={db} />;
        }
        return <PendingPayments currentUser={currentUser} db={db} onBack={handleNavigateDashboard} />;
      case 'interestSubmissions':
        return <InterestSubmissions db={db} onBack={handleNavigateDashboard} />;
      case 'dashboard':
      default:
        return <AdminDashboard setView={setView} onSelect={handleSelectView} currentUser={currentUser} db={db} />;
    }
  };

  return (
    <div className="min-h-screen bg-[#F8FAFC]">
      {isOfflineLocked && (
        <div
          data-testid="banner-superadmin-offline-lock"
          className="bg-amber-50 border-b border-amber-200 px-4 py-2.5 text-xs text-amber-900 flex items-center justify-center gap-2 font-semibold"
        >
          <ShieldAlert className="w-4 h-4 text-amber-600 shrink-0" />
          <span>
            Offline Read-Only Security Lock Active: Connect to the internet to verify live Firebase ID tokens for EFT clearance and privilege mutations.
          </span>
        </div>
      )}
      {renderAdminContent()}
    </div>
  );
};

export default AdminView;
