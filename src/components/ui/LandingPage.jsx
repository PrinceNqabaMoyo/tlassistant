import React, { useState, useEffect } from 'react';
import {
  ChevronDown,
  ShieldCheck,
  Building2,
  Mail,
  Landmark,
  Home,
  Check,
  AlertTriangle,
  CheckCircle2,
  BookOpen,
  Trophy,
  Zap,
  Play,
  Tag,
  Smartphone,
  Laptop,
  Calendar,
} from 'lucide-react';
import FundileLogo from './FundileLogo';
import DemandCaptureForm from './DemandCaptureForm';
import ScrollReveal from './landing/ScrollReveal';
import HeroSilkRibbonCanvas from './landing/HeroSilkRibbonCanvas';
import WorkspaceSimuLearnShowcase from './landing/WorkspaceSimuLearnShowcase';
import PerspectiveShowcase from './landing/PerspectiveShowcase';
import InstallAppModal from './InstallAppModal';
import {
  ACADEMIC_CALENDAR_EVENT,
  fetchAcademicCalendar,
  getCachedAcademicCalendar,
  resolveAcademicCountdown,
} from '../../services/academicCalendarService';
import {
  HERO_COPY,
  PROOF_STRIP_METRICS,
  HIDDEN_CURRICULUM,
  NATIONAL_CURRICULUM_ALIGNMENT,
  PRICING_COPY,
  FAQ,
} from '../../app/constants/landingCopy';

const LANDING_V9_STYLES = `
  .text-brand-gradient {
    background: linear-gradient(92deg, #0A58EB 0%, #1B6EF3 52%, #FF7B00 64%, #FFA000 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    color: transparent;
  }
  .btn-luminous-orange {
    background: linear-gradient(135deg, #FFA000 0%, #FF7700 100%);
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.38),
      0 12px 28px -6px rgba(255, 122, 0, 0.50);
  }
  .btn-luminous-orange:hover {
    filter: brightness(1.04);
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.48),
      0 16px 34px -6px rgba(255, 122, 0, 0.60);
  }
  .btn-luminous-blue {
    background: linear-gradient(135deg, #1E70FF 0%, #0D4ED8 100%);
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.32),
      0 12px 28px -8px rgba(21, 94, 239, 0.46);
  }
  .card-ice-luminous {
    background: linear-gradient(180deg, #F3F8FF 0%, #E7F1FF 100%);
    border: 1px solid #CFE2FF;
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.9),
      0 20px 50px -24px rgba(21, 94, 239, 0.20);
  }
  .card-white-pop {
    background: #FFFFFF;
    border: 1px solid #D6E6FF;
    box-shadow: 0 22px 56px -26px rgba(15, 75, 206, 0.18);
  }
  .section-ice-glow {
    background:
      radial-gradient(52% 48% at 12% 38%, rgba(21, 94, 239, 0.075) 0%, transparent 72%),
      radial-gradient(46% 44% at 88% 62%, rgba(255, 138, 0, 0.08) 0%, transparent 72%);
  }
  .first-fold-stage {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 100vh;
    min-height: 100svh;
    min-height: var(--first-fold-svh, 100svh);
    padding-bottom: max(0.75rem, env(safe-area-inset-bottom, 0px));
  }
  .hero-fold-body {
    flex: 1 1 auto;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding-top: clamp(4.5rem, 10.2svh, 8.25rem);
    padding-bottom: clamp(0.5rem, 1.8svh, 1.75rem);
  }
  .hero-fluid-h1 {
    font-size: clamp(2.2rem, min(8.6vw, 7.2svh), 4.4rem);
  }
  @media (max-height: 760px) and (min-width: 640px) {
    .proof-card-shell { padding-top: 0.85rem !important; padding-bottom: 0.85rem !important; }
    .proof-icon-box { width: 1.85rem !important; height: 1.85rem !important; margin-bottom: 0.25rem !important; }
    .proof-metric-val { font-size: 1.5rem !important; line-height: 1.1 !important; }
    #proof-strip h2 { font-size: 1.55rem !important; margin-bottom: 0.55rem !important; }
  }
  .sapphire-showcase-stage {
    position: relative;
    overflow: hidden;
    background:
      radial-gradient(56% 64% at 86% 18%, rgba(56, 189, 248, 0.42) 0%, transparent 66%),
      radial-gradient(48% 58% at 16% 86%, rgba(255, 145, 0, 0.34) 0%, transparent 66%),
      linear-gradient(128deg, #072563 0%, #1050D8 52%, #1D72FA 100%);
    box-shadow: 0 34px 85px -28px rgba(13, 78, 216, 0.46);
  }
  .header-scroll-veil {
    opacity: 0;
    pointer-events: none;
    transition: opacity 240ms cubic-bezier(0.22, 1, 0.36, 1);
    background: linear-gradient(
      180deg,
      rgba(255, 255, 255, 0.98) 0%,
      rgba(255, 255, 255, 0.94) 64%,
      rgba(255, 255, 255, 0.65) 84%,
      rgba(255, 255, 255, 0) 100%
    );
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    -webkit-mask-image: linear-gradient(to bottom, #000 66%, transparent 100%);
    mask-image: linear-gradient(to bottom, #000 66%, transparent 100%);
  }
  .header-scroll-veil.is-scrolled {
    opacity: 1;
  }
  .royal-chapter-band {
    position: relative;
    overflow: hidden;
    background:
      radial-gradient(45% 65% at 92% 16%, rgba(56, 189, 248, 0.34) 0%, transparent 68%),
      radial-gradient(42% 58% at 10% 90%, rgba(255, 148, 0, 0.28) 0%, transparent 66%),
      linear-gradient(118deg, #062158 0%, #1150D4 55%, #2278FF 100%);
  }
  .royal-chapter-band::before {
    content: "";
    position: absolute;
    width: 580px;
    height: 580px;
    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.16);
    right: -190px;
    top: -220px;
    box-shadow: 0 0 0 56px rgba(255, 255, 255, 0.04), 0 0 0 116px rgba(255, 255, 255, 0.025);
    pointer-events: none;
  }
  @keyframes caretBlink {
    0%, 49% { opacity: 1; }
    50%, 100% { opacity: 0; }
  }
  .typing-caret {
    display: inline-block;
    width: 2px;
    height: 1.05em;
    background-color: #155EEF;
    vertical-align: -0.15em;
    margin-left: 2px;
    animation: caretBlink 0.9s infinite;
  }
  @keyframes submitClickPulse {
    0%, 55% { transform: scale(1); box-shadow: 0 2px 10px rgba(21, 94, 239, 0.28); }
    68% { transform: scale(0.96); box-shadow: 0 0 0 6px rgba(255, 138, 0, 0.34); }
    82%, 100% { transform: scale(1); box-shadow: 0 4px 16px rgba(21, 94, 239, 0.36); }
  }
  .btn-simulated-click {
    animation: submitClickPulse 1.8s ease-in-out infinite;
  }
  @keyframes pointerTap {
    0%, 55% { transform: translate(6px, 6px) scale(1); }
    68% { transform: translate(0px, 0px) scale(0.88); }
    85%, 100% { transform: translate(3px, 3px) scale(1); }
  }
  .simu-pointer {
    display: inline-block;
    animation: pointerTap 1.8s ease-in-out infinite;
  }
  @keyframes beatFill {
    from { width: 0%; }
    to { width: 100%; }
  }
  .beat-progress-active {
    animation: beatFill var(--beat-duration, 3600ms) linear forwards;
  }
`;

const SLOT_ITEMS_BASE = HERO_COPY.typingSubjects;
const SLOT_ITEMS = [...SLOT_ITEMS_BASE, SLOT_ITEMS_BASE[0]];

const LandingPage = ({ db, onGetStarted, onSignIn, onViewSubscription, onNavigatePrivacy }) => {
  const [showInstallModal, setShowInstallModal] = useState(false);
  const [activePerspective, setActivePerspective] = useState('learners');
  const [openFaqIdx, setOpenFaqIdx] = useState(0);
  const [isScrolled, setIsScrolled] = useState(false);
  const [showFloatingInstall, setShowFloatingInstall] = useState(false);
  const [calendarCfg, setCalendarCfg] = useState(() => getCachedAcademicCalendar());
  const [nowTick, setNowTick] = useState(() => Date.now());

  // Cross-browser 100svh + visualViewport synchronization (Samsung Internet, iOS Safari, Chrome, Firefox)
  useEffect(() => {
    if (typeof window === 'undefined') return undefined;
    let lastW = 0;
    const syncFold = () => {
      const w = window.innerWidth || document.documentElement.clientWidth || 0;
      if (w >= 768 || Math.abs(w - lastW) > 24 || !lastW) {
        lastW = w;
        const h = window.visualViewport && w < 768 ? window.visualViewport.height : window.innerHeight;
        if (h > 420) {
          document.documentElement.style.setProperty('--first-fold-svh', `${Math.round(h)}px`);
        }
      }
    };
    const handleOrientation = () => setTimeout(syncFold, 120);
    syncFold();
    window.addEventListener('resize', syncFold, { passive: true });
    window.addEventListener('orientationchange', handleOrientation, { passive: true });
    return () => {
      window.removeEventListener('resize', syncFold);
      window.removeEventListener('orientationchange', handleOrientation);
    };
  }, []);

  // Load Super Admin Academic Calendar from Firestore + live minute countdown tick
  useEffect(() => {
    let active = true;
    fetchAcademicCalendar(db).then((loaded) => {
      if (active) setCalendarCfg(loaded);
    });
    const onCalendarEvent = (e) => {
      setCalendarCfg(e?.detail || getCachedAcademicCalendar());
    };
    window.addEventListener(ACADEMIC_CALENDAR_EVENT, onCalendarEvent);
    const interval = setInterval(() => setNowTick(Date.now()), 60000);
    return () => {
      active = false;
      window.removeEventListener(ACADEMIC_CALENDAR_EVENT, onCalendarEvent);
      clearInterval(interval);
    };
  }, [db]);

  const academicCountdown = resolveAcademicCountdown(calendarCfg, nowTick);

  // Super Admin Landing CTA Posture Sync
  const [landingCtaMode, setLandingCtaMode] = useState(() =>
    typeof window !== 'undefined'
      ? localStorage.getItem('fundile_landing_cta_mode') || 'free_trial'
      : 'free_trial'
  );

  useEffect(() => {
    const handleStorageChange = () => {
      setLandingCtaMode(localStorage.getItem('fundile_landing_cta_mode') || 'free_trial');
    };
    window.addEventListener('storage', handleStorageChange);
    return () => window.removeEventListener('storage', handleStorageChange);
  }, []);

  const isDirectAuthMode = landingCtaMode === 'direct_auth';

  // Upward infinite slot-machine reel (1,400ms per subject, 10,000ms pause on 'every subject.')
  const [slotIdx, setSlotIdx] = useState(0);
  const [isReelResetting, setIsReelResetting] = useState(false);

  useEffect(() => {
    const isEverySubject = slotIdx === SLOT_ITEMS_BASE.length - 1;
    const delay = isEverySubject ? 10000 : 1400;
    const reelTimer = setTimeout(() => {
      setSlotIdx((currentIdx) => (currentIdx >= SLOT_ITEMS.length - 1 ? 1 : currentIdx + 1));
    }, delay);
    return () => clearTimeout(reelTimer);
  }, [slotIdx]);

  useEffect(() => {
    if (slotIdx === SLOT_ITEMS.length - 1) {
      const resetTimer = setTimeout(() => {
        setIsReelResetting(true);
        setSlotIdx(0);
      }, 380);
      return () => clearTimeout(resetTimer);
    }
    if (isReelResetting) {
      const raf = requestAnimationFrame(() => setIsReelResetting(false));
      return () => cancelAnimationFrame(raf);
    }
    return undefined;
  }, [slotIdx, isReelResetting]);

  // Deterministic inspection hook for Playwright slot-state verification
  useEffect(() => {
    if (typeof window === 'undefined') return undefined;
    window.__setLandingSlotIndex = (idx) => {
      setIsReelResetting(true);
      setSlotIdx(idx);
    };
    return () => {
      delete window.__setLandingSlotIndex;
    };
  }, []);

  // Option C borderless top-fade frosted scroll veil on scrollY > 24px & floating install reveal > 320px
  useEffect(() => {
    const handleScroll = () => {
      const y = window.scrollY || window.pageYOffset || 0;
      setIsScrolled(y > 24);
      setShowFloatingInstall(y > 320);
    };
    window.addEventListener('scroll', handleScroll, { passive: true });
    handleScroll();
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const scrollToSection = (id) => {
    const el = document.getElementById(id);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  };

  return (
    <div
      id="top"
      className="relative min-h-screen bg-white text-[#061B3A] font-sans antialiased selection:bg-[#155EEF]/15 selection:text-[#155EEF] overflow-x-hidden"
    >
      <style>{LANDING_V9_STYLES}</style>

      {/* ===================================================================== */}
      {/* FLOATING TOP HEADER: Original Logo + [Sign in] + 2-Line [2-week free] */}
      {/* ===================================================================== */}
      <header id="floating-header" className="fixed top-0 left-0 right-0 z-40 pointer-events-none">
        <div
          id="header-scroll-veil"
          data-testid="header-scroll-veil"
          className={`header-scroll-veil absolute inset-x-0 top-0 h-28 sm:h-32 ${
            isScrolled ? 'is-scrolled' : ''
          }`}
        />

        <div className="relative z-10 w-full max-w-7xl mx-auto px-3.5 sm:px-8 pt-3 sm:pt-4 flex items-center justify-between gap-2">
          <button
            type="button"
            aria-label="Fundile home"
            onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
            className="text-[#13519C] flex items-center pointer-events-auto -ml-1 sm:-ml-2 shrink-0 cursor-pointer drop-shadow-[0_2px_10px_rgba(255,255,255,0.9)]"
          >
            <FundileLogo
              viewBox="112 15 2150 710"
              wordmarkColor="#13519C"
              className="h-11 sm:h-16 md:h-[4.5rem] w-auto transition-transform duration-200"
              style={{
                transform: isScrolled ? 'scale(0.92)' : 'scale(1)',
                transformOrigin: 'left center',
              }}
            />
          </button>

          {/* Decluttered Top Actions: Sign in + Compact 2-Line 2-week free trial ONLY */}
          <div className="flex items-center gap-2 sm:gap-3 pointer-events-auto shrink-0">
            <button
              type="button"
              data-testid="btn-landing-signin"
              onClick={onSignIn}
              className="inline-flex items-center justify-center rounded-2xl border border-white/95 bg-white/95 backdrop-blur-md px-3.5 py-2 sm:px-5 sm:py-2.5 text-xs sm:text-sm font-bold text-[#061B3A] shadow-[0_10px_26px_-6px_rgba(6,27,58,0.22)] hover:bg-[#EEF5FF] hover:text-[#155EEF] transition whitespace-nowrap cursor-pointer"
            >
              Sign in
            </button>

            <button
              type="button"
              data-testid="btn-landing-signup"
              onClick={onGetStarted}
              className="btn-luminous-orange text-white px-3 py-1.5 sm:px-4 sm:py-2 rounded-2xl transition-all duration-200 hover:scale-[1.03] active:scale-95 text-center leading-tight flex flex-col items-center justify-center shrink-0 whitespace-nowrap cursor-pointer"
            >
              {isDirectAuthMode ? (
                <>
                  <span className="text-[10px] sm:text-[11px] font-semibold text-amber-100 tracking-tight leading-tight">
                    Create
                  </span>
                  <span className="text-xs sm:text-sm font-extrabold tracking-tight leading-tight">
                    account
                  </span>
                </>
              ) : (
                <>
                  <span className="text-[10px] sm:text-[11px] font-semibold text-amber-100 tracking-tight leading-tight">
                    2-week
                  </span>
                  <span className="text-xs sm:text-sm font-extrabold tracking-tight leading-tight">
                    free trial
                  </span>
                </>
              )}
            </button>
          </div>
        </div>
      </header>

      <main>
        {/* ===================================================================== */}
        {/* FIRST-FOLD STAGE (100svh across Samsung Internet, Safari, Chrome, FF) */}
        {/* ===================================================================== */}
        <div id="first-fold-stage" className="first-fold-stage bg-white">
          {/* 1. HERO STAGE: Sweeping Graduation Tassel + Left-Aligned Afacad H1 */}
          <section
            id="learner-screen-top"
            className="hero-fold-body relative overflow-hidden bg-white scroll-mt-28"
          >
            <HeroSilkRibbonCanvas />

            <div className="relative z-10 w-full max-w-6xl mx-auto px-5 sm:px-8">
              <div className="max-w-2xl text-left">
                {/* Eyebrow + Short Orange Accent Bar + Mobile & Desktop Availability Line */}
                <p className="text-xs sm:text-lg font-semibold text-[#155EEF] leading-snug tracking-tight">
                  Grade 7–12 personalized
                  <br className="sm:hidden" /> learning management system
                </p>
                <div className="mt-1.5 sm:mt-2 w-14 h-1 rounded-full bg-gradient-to-r from-[#FFA000] to-[#FF7300]" />
                <p
                  data-testid="hero-device-line"
                  className="mt-1.5 sm:mt-2 mb-2 sm:mb-4 inline-flex items-center gap-1.5 text-[11px] sm:text-xs font-semibold text-[#476082] tracking-tight"
                >
                  <Smartphone className="w-3.5 h-3.5 text-[#155EEF] shrink-0" />
                  <Laptop className="w-4 h-4 text-[#155EEF] shrink-0" />
                  <span>{HERO_COPY.deviceLine}</span>
                </p>

                {/* Left-Aligned Afacad H1 + Upward Slot Machine */}
                <h1
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="font-bold tracking-tight text-[#061B3A]"
                >
                  <span className="hero-fluid-h1 block leading-[1.03] text-[#061B3A]">
                    {HERO_COPY.titlePrefix}
                  </span>

                  <span
                    className="hero-fluid-h1 block overflow-hidden mt-0.5"
                    style={{ height: '1.15em', lineHeight: '1.15' }}
                    aria-live="polite"
                    aria-label={SLOT_ITEMS[slotIdx]}
                  >
                    <span
                      className="relative block"
                      style={{
                        transform: `translateY(calc(${-slotIdx} * 1.15em))`,
                        transition: isReelResetting
                          ? 'none'
                          : 'transform 0.35s cubic-bezier(0.4,0,0.2,1)',
                        lineHeight: '1.15',
                        willChange: 'transform',
                      }}
                    >
                      {SLOT_ITEMS.map((item, i) => {
                        const isEverySubject = item === 'every subject.';
                        const isLongTitle =
                          item === 'Mathematical Literacy' || item === 'Technical Mathematics';
                        return (
                          <span
                            key={`${item}-${i}`}
                            data-testid={
                              isEverySubject && i === SLOT_ITEMS_BASE.length - 1
                                ? 'slot-every-subject'
                                : undefined
                            }
                            className="flex items-center whitespace-nowrap"
                            style={{ height: '1.15em' }}
                          >
                            {isEverySubject ? (
                              <>
                                <span className="text-[#155EEF]">every subject</span>
                                <span className="text-[#FF8A00]">.</span>
                              </>
                            ) : isLongTitle ? (
                              <span className="text-[#FF8A00] text-[0.78em] sm:text-[0.86em] leading-none">
                                {item}
                              </span>
                            ) : (
                              <span className="text-[#FF8A00]">{item}</span>
                            )}
                          </span>
                        );
                      })}
                    </span>
                  </span>
                </h1>

                {/* High-Contrast Summary Copy */}
                <p className="mt-2.5 sm:mt-4 text-sm sm:text-lg lg:text-xl text-[#243B5A] max-w-[18rem] sm:max-w-xl leading-snug sm:leading-relaxed font-medium">
                  {HERO_COPY.summary}
                </p>

                {/* Hero Bottom Exploration Pills: ONLY [How it works ↓] + [Pricing] */}
                <div className="mt-4 sm:mt-6 flex flex-wrap items-center gap-2.5 sm:gap-4">
                  <button
                    type="button"
                    data-testid="btn-landing-how-it-works"
                    onClick={() => scrollToSection('glimpse')}
                    className="inline-flex items-center gap-2 sm:gap-2.5 rounded-full bg-white px-4 sm:px-6 py-2.5 sm:py-3 text-xs sm:text-base font-bold text-[#061B3A] border border-[#CFE2FF] shadow-[0_14px_30px_-10px_rgba(21,94,239,0.24)] hover:border-[#155EEF] hover:bg-[#EEF5FF]/70 hover:-translate-y-0.5 transition cursor-pointer"
                  >
                    <span className="w-5 h-5 sm:w-6 sm:h-6 rounded-full bg-[#155EEF] text-white inline-flex items-center justify-center shrink-0 shadow-[0_4px_10px_rgba(21,94,239,0.38)]">
                      <Play className="w-2.5 h-2.5 sm:w-3 sm:h-3 ml-0.5 fill-current" />
                    </span>
                    <span>{HERO_COPY.secondaryCta}</span>
                  </button>

                  <button
                    type="button"
                    data-testid="btn-landing-pricing"
                    onClick={() => scrollToSection('pricing')}
                    className="inline-flex items-center gap-1.5 sm:gap-2 rounded-full bg-white/95 backdrop-blur-sm px-4 sm:px-6 py-2.5 sm:py-3 text-xs sm:text-base font-bold text-[#061B3A] border-[1.5px] border-[#155EEF]/65 shadow-[0_12px_26px_-10px_rgba(21,94,239,0.18)] hover:bg-[#EEF5FF] hover:border-[#155EEF] hover:-translate-y-0.5 transition cursor-pointer"
                  >
                    <Tag className="w-3.5 h-3.5 sm:w-4 sm:h-4 text-[#155EEF] shrink-0" />
                    <span>{HERO_COPY.pricingPillCta}</span>
                  </button>
                </div>

                {/* Hero Closing Line: Free trial — No card required. Plans from R80/month */}
                <div className="mt-3.5 sm:mt-6 flex items-center gap-2.5 sm:gap-3 max-w-lg">
                  <span className="h-px w-6 sm:w-12 bg-[#CFE2FF] shrink-0" />
                  <p className="text-[11px] sm:text-sm font-medium text-[#476082]">
                    <button
                      type="button"
                      data-testid="btn-hero-primary-cta"
                      onClick={onGetStarted}
                      className="font-bold text-[#FF7A00] hover:underline underline-offset-4 cursor-pointer"
                    >
                      {isDirectAuthMode ? 'Create account' : 'Free trial'}
                    </button>
                    {!isDirectAuthMode && <span> — {HERO_COPY.trialNote} </span>}
                    {isDirectAuthMode && <span> · </span>}
                    <button
                      type="button"
                      data-testid="hero-pricing-anchor"
                      onClick={() => scrollToSection('pricing')}
                      className="font-bold text-[#155EEF] hover:underline underline-offset-4 cursor-pointer"
                    >
                      {HERO_COPY.pricingAnchorLabel}
                    </button>
                  </p>
                  <span className="h-px flex-1 bg-[#CFE2FF] hidden sm:block" />
                </div>
              </div>
            </div>
          </section>

          {/* ===================================================================== */}
          {/* 2. PROOF STRIP HEADED BY "Use Fundile, become a top student."         */}
          {/* ===================================================================== */}
          <section id="proof-strip" className="shrink-0 pt-1 sm:pt-2 pb-1 sm:pb-3 px-4 sm:px-6">
            <div className="max-w-6xl mx-auto">
              <h2
                data-testid="proof-strip-heading"
                style={{ fontFamily: 'Afacad, sans-serif' }}
                className="text-lg sm:text-3xl lg:text-[2.15rem] font-bold tracking-tight text-center text-[#061B3A] mb-2 sm:mb-3.5"
              >
                Use Fundile, <span className="text-brand-gradient">become a top student</span>
                <span className="text-[#FF8A00]">.</span>
              </h2>

              <div className="proof-card-shell card-ice-luminous rounded-[20px] sm:rounded-[26px] px-3.5 sm:px-6 py-2.5 sm:py-5">
                <div className="grid grid-cols-2 lg:grid-cols-5 gap-y-2.5 gap-x-3 sm:gap-y-4 sm:gap-x-4 lg:gap-0 lg:divide-x lg:divide-[#CFE2FF]">
                  {PROOF_STRIP_METRICS.map((metric) => {
                    const isAmber = metric.key === 'verified';
                    return (
                      <div
                        key={metric.value}
                        className="px-1 sm:px-2.5 flex items-center sm:flex-col gap-2 sm:gap-0 text-left sm:text-center"
                      >
                        <div
                          className={`proof-icon-box w-7 h-7 sm:w-9 sm:h-9 rounded-xl bg-white flex items-center justify-center shrink-0 sm:mb-2 ${
                            isAmber
                              ? 'text-[#FF7A00] border border-[#FFE0B2] shadow-[0_6px_16px_-4px_rgba(255,122,0,0.25)]'
                              : 'text-[#155EEF] border border-[#D6E6FF] shadow-[0_6px_16px_-4px_rgba(21,94,239,0.22)]'
                          }`}
                        >
                          {metric.key === 'subjects' && <BookOpen className="w-4 h-4 sm:w-5 sm:h-5" />}
                          {metric.key === 'topics' && <Trophy className="w-4 h-4 sm:w-5 sm:h-5" />}
                          {metric.key === 'verified' && <ShieldCheck className="w-4 h-4 sm:w-5 sm:h-5" />}
                          {metric.key === 'data' && <Zap className="w-4 h-4 sm:w-5 sm:h-5" />}
                        </div>
                        <div className="min-w-0">
                          <div
                            style={{ fontFamily: 'Afacad, sans-serif' }}
                            className={`proof-metric-val text-[15px] sm:text-2xl lg:text-[1.7rem] font-bold tracking-tight leading-tight whitespace-nowrap ${metric.accentClass}`}
                          >
                            {metric.value}
                          </div>
                          <div className="text-[10px] sm:text-xs text-[#476082] font-medium leading-tight">
                            {metric.caption}
                          </div>
                        </div>
                      </div>
                    );
                  })}

                  {/* 5th Pillar: Live South African Academic Calendar Countdown */}
                  <div
                    data-testid="proof-academic-countdown"
                    className="col-span-2 lg:col-span-1 pt-2 lg:pt-0 border-t border-[#CFE2FF]/80 lg:border-t-0 px-1 sm:px-2.5 flex items-center justify-center lg:flex-col gap-2 lg:gap-0 text-left lg:text-center"
                  >
                    <div className="proof-icon-box w-7 h-7 sm:w-9 sm:h-9 rounded-xl bg-white text-[#FF7A00] border border-[#FFE0B2] shadow-[0_6px_16px_-4px_rgba(255,122,0,0.25)] flex items-center justify-center shrink-0 lg:mb-2">
                      <Calendar className="w-4 h-4 sm:w-5 sm:h-5" />
                    </div>
                    <div className="min-w-0 flex items-baseline gap-2 lg:block">
                      <div
                        data-testid="academic-countdown-value"
                        style={{ fontFamily: 'Afacad, sans-serif' }}
                        className="proof-metric-val text-[15px] sm:text-2xl lg:text-[1.7rem] font-bold text-[#FF7A00] tracking-tight leading-tight whitespace-nowrap"
                      >
                        {academicCountdown.value}
                      </div>
                      <div
                        data-testid="academic-countdown-caption"
                        className="text-[10px] sm:text-xs text-[#476082] font-medium leading-tight whitespace-nowrap"
                      >
                        {academicCountdown.caption}
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </section>
        </div>

        {/* ===================================================================== */}
        {/* 3. CENTERPIECE: SELF-CONTAINED SUBJECT SCREENS + SIMULEARN STAGE      */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section
            id="glimpse"
            className="relative py-20 px-4 sm:px-6 section-ice-glow scroll-mt-28"
          >
            <WorkspaceSimuLearnShowcase />
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 4. LIVING 4-STAKEHOLDER INTERACTIVE COCKPIT STAGE                     */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section id="audiences" className="py-20 px-4 sm:px-6 scroll-mt-28">
            <div id="how-it-works" className="scroll-mt-28">
              <PerspectiveShowcase
                activePerspective={activePerspective}
                onSelectPerspective={setActivePerspective}
                onGetStarted={onGetStarted}
                onSignIn={onSignIn}
                isLightPalette={true}
              />
            </div>
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 5. ELECTRIC ROYAL-COBALT CHAPTER BAND: WHY A PERSONAL LMS WINS        */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section
            id="why-fundile"
            className="royal-chapter-band py-24 px-6 my-6 scroll-mt-28 text-white"
          >
            <div className="relative z-10 max-w-6xl mx-auto">
              <div className="max-w-3xl">
                <p className="text-xs sm:text-sm font-bold uppercase tracking-[0.18em] text-[#FFB84D]">
                  {HIDDEN_CURRICULUM.eyebrow}
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-3 text-4xl sm:text-5xl font-bold text-white tracking-tight leading-[1.08]"
                >
                  {HIDDEN_CURRICULUM.title}
                </h2>
                <p className="mt-4 text-base text-sky-100 leading-relaxed">
                  {HIDDEN_CURRICULUM.body}
                </p>
              </div>

              <div className="mt-12 grid gap-6 md:grid-cols-2">
                {/* The Old Way */}
                <div className="rounded-[28px] bg-white/12 backdrop-blur-md p-8 border border-white/22">
                  <div className="flex items-center gap-3 mb-5">
                    <div className="w-10 h-10 rounded-xl bg-white/15 text-rose-200 flex items-center justify-center border border-white/20">
                      <AlertTriangle className="w-5 h-5" />
                    </div>
                    <div>
                      <p className="text-xs font-bold uppercase tracking-wider text-rose-200">
                        The Old Way
                      </p>
                      <h3
                        style={{ fontFamily: 'Afacad, sans-serif' }}
                        className="text-2xl font-bold text-white leading-tight"
                      >
                        {HIDDEN_CURRICULUM.oldWayTitle}
                      </h3>
                    </div>
                  </div>
                  <ul className="space-y-3.5 text-sm text-sky-100">
                    {HIDDEN_CURRICULUM.oldWayPoints.map((pt) => (
                      <li key={pt.lead} className="flex items-start gap-3">
                        <span className="text-rose-300 font-bold mt-0.5">✕</span>
                        <span>
                          <strong className="text-white">{pt.lead}</strong> {pt.detail}
                        </span>
                      </li>
                    ))}
                  </ul>
                </div>

                {/* The Fundile Way */}
                <div className="rounded-[28px] bg-white text-[#061B3A] p-8 border-2 border-[#FFA000] shadow-[0_28px_70px_-18px_rgba(3,18,48,0.46)]">
                  <div className="flex items-center gap-3 mb-5">
                    <div className="w-10 h-10 rounded-xl bg-[#FFF4E5] text-[#FF7A00] flex items-center justify-center border border-[#FFD699]">
                      <CheckCircle2 className="w-5 h-5" />
                    </div>
                    <div>
                      <p className="text-xs font-bold uppercase tracking-wider text-[#FF7A00]">
                        The Fundile Way
                      </p>
                      <h3
                        style={{ fontFamily: 'Afacad, sans-serif' }}
                        className="text-2xl font-bold text-[#061B3A] leading-tight"
                      >
                        {HIDDEN_CURRICULUM.fundileWayTitle}
                      </h3>
                    </div>
                  </div>
                  <ul className="space-y-3.5 text-sm text-[#243B5A]">
                    {HIDDEN_CURRICULUM.fundileWayPoints.map((pt) => (
                      <li key={pt.lead} className="flex items-start gap-3">
                        <span className="text-emerald-600 font-extrabold mt-0.5">✓</span>
                        <span>
                          <strong className="text-[#061B3A]">{pt.lead}</strong> {pt.detail}
                        </span>
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 6. NATIONAL CURRICULUM STANDARDS (Public, Independent & Home Ed)      */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section id="standards" className="py-20 px-6 scroll-mt-28">
            <div className="max-w-6xl mx-auto">
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-start">
                <div className="lg:col-span-5">
                  <p className="text-xs sm:text-sm font-bold uppercase tracking-[0.18em] text-[#155EEF]">
                    {NATIONAL_CURRICULUM_ALIGNMENT.eyebrow}
                  </p>
                  <h2
                    style={{ fontFamily: 'Afacad, sans-serif' }}
                    className="mt-3 text-4xl sm:text-5xl font-bold text-[#061B3A] tracking-tight leading-[1.08]"
                  >
                    {NATIONAL_CURRICULUM_ALIGNMENT.title}
                  </h2>
                  <p className="mt-4 text-sm sm:text-base text-[#243B5A] leading-relaxed">
                    {NATIONAL_CURRICULUM_ALIGNMENT.intro}
                  </p>
                </div>

                <div className="lg:col-span-7 grid gap-5 sm:grid-cols-3">
                  {NATIONAL_CURRICULUM_ALIGNMENT.cards.map((card) => {
                    const iconWrap =
                      card.key === 'public'
                        ? 'bg-white text-[#155EEF] border border-[#D6E6FF]'
                        : card.key === 'independent'
                        ? 'bg-white text-[#FF7A00] border border-[#FFD699]'
                        : 'bg-white text-emerald-600 border border-emerald-200';
                    return (
                      <div
                        key={card.key}
                        className="rounded-2xl card-ice-luminous p-6 hover:-translate-y-1 transition duration-200"
                      >
                        <div
                          className={`w-10 h-10 rounded-xl shadow-2xs flex items-center justify-center mb-4 ${iconWrap}`}
                        >
                          {card.key === 'public' && <Landmark className="w-5 h-5" />}
                          {card.key === 'independent' && <ShieldCheck className="w-5 h-5" />}
                          {card.key === 'home' && <Home className="w-5 h-5" />}
                        </div>
                        <h3
                          style={{ fontFamily: 'Afacad, sans-serif' }}
                          className="text-xl font-bold text-[#061B3A]"
                        >
                          {card.title}
                        </h3>
                        <p className="mt-2 text-xs sm:text-sm text-[#243B5A] leading-relaxed">
                          {card.body}
                        </p>
                      </div>
                    );
                  })}
                </div>
              </div>
            </div>
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 7. PRICING: R80 / MONTH · R150 / TERM · R500 / YEAR + SCHOOLS CARD    */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section id="pricing" className="py-20 px-6 section-ice-glow scroll-mt-28">
            <div className="max-w-5xl mx-auto">
              <div className="text-center max-w-2xl mx-auto">
                <p className="text-xs sm:text-sm font-bold uppercase tracking-[0.18em] text-[#155EEF]">
                  {PRICING_COPY.eyebrow}
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-3 text-4xl sm:text-5xl font-bold text-[#061B3A] tracking-tight leading-[1.08]"
                >
                  {PRICING_COPY.titleLead}
                  <br />
                  <span className="text-brand-gradient">{PRICING_COPY.titleHighlight}</span>
                </h2>
                <p className="mt-4 text-sm sm:text-base text-[#476082]">{PRICING_COPY.anchor}</p>
              </div>

              <div className="mt-14 grid gap-6 md:grid-cols-3 items-stretch">
                {PRICING_COPY.tiers.map((tier) => {
                  const isFeatured = Boolean(tier.featured);
                  const badgeCls =
                    tier.key === 'monthly'
                      ? 'bg-[#EEF5FF] text-[#155EEF]'
                      : tier.key === 'term'
                      ? 'bg-[#FFF4E5] text-[#FF7A00] border border-[#FFD699]'
                      : 'bg-emerald-50 text-emerald-700 border border-emerald-200';

                  return (
                    <div
                      key={tier.key}
                      data-testid={`pricing-card-${tier.key}`}
                      className={
                        isFeatured
                          ? 'rounded-3xl bg-gradient-to-b from-[#FFFFFF] via-[#F7FAFF] to-[#EDF4FF] p-8 border-2 border-[#155EEF] relative shadow-[0_28px_68px_-20px_rgba(21,94,239,0.34)] flex flex-col justify-between md:-translate-y-2'
                          : 'rounded-3xl card-white-pop p-8 hover:-translate-y-1 transition flex flex-col justify-between'
                      }
                    >
                      {tier.ribbon && (
                        <span className="absolute -top-3.5 left-8 rounded-full btn-luminous-orange px-4 py-1 text-xs font-extrabold text-white">
                          {tier.ribbon}
                        </span>
                      )}

                      <div>
                        <div
                          className={`flex items-center justify-between ${
                            isFeatured ? 'mt-1' : ''
                          }`}
                        >
                          <p
                            className={`text-sm font-extrabold ${
                              isFeatured ? 'text-[#FF7A00]' : 'text-[#155EEF]'
                            }`}
                          >
                            {tier.name}
                          </p>
                          <span
                            className={`text-[11px] font-bold px-2.5 py-0.5 rounded-full ${badgeCls}`}
                          >
                            {tier.badge}
                          </span>
                        </div>

                        <p className="mt-4">
                          <span
                            style={{ fontFamily: 'Afacad, sans-serif' }}
                            className={`text-5xl font-bold ${
                              isFeatured ? 'text-[#155EEF]' : 'text-[#061B3A]'
                            }`}
                          >
                            {tier.price}
                          </span>
                          <span className="text-[#476082]"> {tier.cadence}</span>
                        </p>

                        <p className="mt-2 text-xs sm:text-sm text-[#476082]">{tier.summary}</p>

                        <ul className="mt-6 pt-6 border-t border-[#CFE2FF]/60 space-y-2.5 text-xs sm:text-sm text-[#243B5A]">
                          {tier.features.map((feat, idx) => (
                            <li key={feat} className="flex items-start gap-2">
                              <Check
                                className={`w-4 h-4 shrink-0 mt-0.5 ${
                                  isFeatured ? 'text-[#FF7A00]' : 'text-emerald-600'
                                }`}
                              />
                              <span>
                                {idx === 0 && tier.key !== 'monthly' ? <strong>{feat}</strong> : feat}
                              </span>
                            </li>
                          ))}
                        </ul>
                      </div>

                      <button
                        type="button"
                        onClick={
                          tier.key === 'monthly'
                            ? onGetStarted
                            : onViewSubscription || onGetStarted
                        }
                        className={
                          isFeatured
                            ? 'mt-8 w-full rounded-full btn-luminous-orange py-3.5 text-center text-sm font-extrabold text-white transition cursor-pointer'
                            : 'mt-8 w-full rounded-full border-[1.5px] border-[#CFE2FF] bg-[#EEF5FF]/55 py-3 text-center text-sm font-bold text-[#155EEF] hover:bg-[#EEF5FF] hover:border-[#155EEF] transition cursor-pointer'
                        }
                      >
                        {isDirectAuthMode ? tier.directCta : tier.cta}
                      </button>
                    </div>
                  );
                })}
              </div>

              {/* Schools & SGB Institutional Card */}
              <div className="mt-10 rounded-3xl border border-[#CFE2FF] bg-gradient-to-r from-[#E9F2FF] via-[#F6FAFF] to-[#FFF2DE] p-6 sm:p-8 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-5 shadow-[0_18px_45px_-24px_rgba(21,94,239,0.22)]">
                <div className="space-y-1.5 max-w-2xl">
                  <div className="flex items-center gap-2">
                    <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold uppercase tracking-wider bg-[#155EEF] text-white">
                      {PRICING_COPY.schools.badge}
                    </span>
                    <span className="text-sm font-bold text-[#061B3A]">
                      {PRICING_COPY.schools.title}
                    </span>
                  </div>
                  <p className="text-xs sm:text-sm text-[#243B5A] leading-relaxed">
                    {PRICING_COPY.schools.body}
                  </p>
                </div>
                <a
                  href={PRICING_COPY.schools.href}
                  className="shrink-0 inline-flex items-center justify-center rounded-full btn-luminous-blue text-white px-6 py-3 text-xs sm:text-sm font-bold transition whitespace-nowrap"
                >
                  {PRICING_COPY.schools.cta}
                </a>
              </div>
            </div>
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 8. INTERACTIVE 5-QUESTION COLLAPSIBLE FAQ ACCORDION                   */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section id="faq" className="py-16 px-6 scroll-mt-28">
            <div className="max-w-3xl mx-auto">
              <div className="text-center mb-10">
                <p className="text-xs sm:text-sm font-bold uppercase tracking-[0.18em] text-[#155EEF]">
                  {FAQ.eyebrow}
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-2 text-3xl sm:text-4xl font-bold text-[#061B3A] tracking-tight"
                >
                  {FAQ.title}
                </h2>
              </div>

              <div className="divide-y divide-[#CFE2FF]/70 border-t border-b border-[#CFE2FF]/70">
                {FAQ.items.map((item, idx) => {
                  const isOpen = openFaqIdx === idx;
                  return (
                    <div
                      key={item.q}
                      className={`py-4 transition-all ${
                        isOpen ? 'bg-gradient-to-r from-[#EEF5FF]/80 to-transparent rounded-2xl px-4' : ''
                      }`}
                    >
                      <button
                        type="button"
                        aria-expanded={isOpen}
                        onClick={() => setOpenFaqIdx(isOpen ? -1 : idx)}
                        className="w-full flex items-center justify-between gap-4 text-left cursor-pointer py-1"
                      >
                        <span className="text-sm sm:text-base font-bold text-[#061B3A]">
                          {item.q}
                        </span>
                        <ChevronDown
                          className={`w-5 h-5 text-[#155EEF] shrink-0 transition-transform duration-200 ${
                            isOpen ? 'rotate-180' : ''
                          }`}
                        />
                      </button>
                      {isOpen && (
                        <p className="pt-2.5 pb-1 text-xs sm:text-sm text-[#243B5A] leading-relaxed">
                          {item.a}
                        </p>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 8B. DEMAND CAPTURE & EARLY CURRICULUM WAITLIST                        */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section id="interest-form" className="py-8 px-6 max-w-6xl mx-auto scroll-mt-28">
            <DemandCaptureForm db={db} isLightPalette={true} />
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 8C. ELECTRIC ROYAL-COBALT CLOSING CTA BANNER                          */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section id="final-cta" className="px-4 sm:px-6 pt-6 pb-8">
            <div className="max-w-6xl mx-auto royal-chapter-band rounded-[32px] px-6 py-16 sm:py-20 text-center text-white shadow-[0_30px_80px_-24px_rgba(13,78,216,0.48)]">
              <div className="relative z-10 max-w-2xl mx-auto">
                <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#FFB84D]">
                  Your Next Step Starts Here
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-3 text-3xl sm:text-5xl font-bold tracking-tight text-white leading-[1.08]"
                >
                  The future belongs to learners who own their learning.
                </h2>
                <p className="mt-4 text-sm sm:text-base text-sky-100 leading-relaxed">
                  Start your 2-week free trial today—all 9 subjects across Grades 7–12 included, no
                  card required. Plans from R80/month.
                </p>
                <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-3.5">
                  <button
                    type="button"
                    onClick={onGetStarted}
                    className="w-full sm:w-auto rounded-full btn-luminous-orange px-8 py-3.5 text-base font-extrabold text-white transition transform hover:-translate-y-0.5 cursor-pointer"
                  >
                    {isDirectAuthMode ? 'Create Account →' : '2-week free trial →'}
                  </button>
                  <button
                    type="button"
                    onClick={() => scrollToSection('pricing')}
                    className="w-full sm:w-auto rounded-full border border-white/30 bg-white/12 hover:bg-white/22 px-7 py-3.5 text-base font-semibold text-white transition cursor-pointer"
                  >
                    Compare Passes (R80 · R150 · R500)
                  </button>
                </div>
              </div>
            </div>
          </section>
        </ScrollReveal>
      </main>

      {/* ===================================================================== */}
      {/* 9. STREAMLINED FOOTER (Original Logo Font Color Preserved)            */}
      {/* ===================================================================== */}
      <footer className="mt-16 border-t border-[#CFE2FF]/70 bg-gradient-to-b from-white to-[#F5F9FF] pt-12 pb-8 px-6">
        <div className="max-w-6xl mx-auto">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-8 mb-10">
            <div className="space-y-4">
              <FundileLogo
                viewBox="112 15 2150 710"
                wordmarkColor="#13519C"
                className="h-12 sm:h-14 w-auto"
              />

              <div className="flex flex-wrap items-center gap-3 pt-1">
                <span className="inline-flex items-center px-2.5 py-1 rounded-md bg-emerald-50 text-emerald-800 text-[11px] font-bold border border-emerald-200">
                  <ShieldCheck className="w-3.5 h-3.5 mr-1 text-emerald-600" />
                  POPIA Compliant (Sec 35)
                </span>
                <span className="inline-flex items-center px-2.5 py-1 rounded-md bg-[#EEF5FF] text-[#155EEF] text-[11px] font-bold border border-[#CFE2FF]">
                  <Check className="w-3.5 h-3.5 mr-1 text-[#FF8A00]" />
                  100% National Standard
                </span>
              </div>

              <div className="pt-1">
                <button
                  type="button"
                  data-testid="btn-footer-install-app"
                  onClick={() => setShowInstallModal(true)}
                  className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl btn-luminous-blue text-white text-xs font-bold transition cursor-pointer"
                >
                  <span>📲 Install App on Mobile &amp; Desktop</span>
                </button>
              </div>
            </div>

            <div>
              <h4 className="text-xs font-bold uppercase tracking-wider text-[#061B3A] mb-3">
                Institutional &amp; Legal
              </h4>
              <ul className="space-y-2 text-xs text-[#243B5A]">
                <li>
                  <a
                    href="mailto:info@fundile.com"
                    className="hover:text-[#155EEF] transition flex items-center gap-1.5"
                  >
                    <Mail className="w-3.5 h-3.5 text-[#476082]" /> info@fundile.com
                  </a>
                </li>
                <li>
                  <a
                    href="mailto:info@fundile.com?subject=School%20Pricing%20%26%20Institutional%20Inquiry"
                    className="hover:text-[#155EEF] transition flex items-center gap-1.5 font-bold text-[#155EEF]"
                  >
                    <Building2 className="w-3.5 h-3.5" /> Institutional Inquiries
                  </a>
                </li>
                <li>
                  <button
                    type="button"
                    onClick={() => {
                      if (typeof onNavigatePrivacy === 'function') {
                        onNavigatePrivacy();
                      } else {
                        window.location.href = '/privacy';
                      }
                    }}
                    className="hover:text-[#155EEF] transition flex items-center gap-1.5 cursor-pointer text-left"
                  >
                    <ShieldCheck className="w-3.5 h-3.5 text-[#476082]" /> Privacy Policy (POPIA)
                  </button>
                </li>
                <li>
                  <button
                    type="button"
                    onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
                    className="hover:text-[#155EEF] transition cursor-pointer font-semibold"
                  >
                    Back to Top
                  </button>
                </li>
              </ul>
            </div>
          </div>

          <div className="border-t border-[#CFE2FF]/70 pt-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-[#476082] text-xs">
            <div>
              © {new Date().getFullYear()} Fundile. All rights reserved. 100% Aligned with South
              African National Curriculum Standards.
            </div>
            <div className="text-[#647D9E] text-[11px]">
              Trusted preparation for public, private, and independent school examinations
              nationwide.
            </div>
          </div>
        </div>
      </footer>

      {/* ===================================================================== */}
      {/* FLOATING ACTION BUTTON: INSTALL FREE APP (Reveals past Hero fold)     */}
      {/* ===================================================================== */}
      <div
        className={`fixed bottom-5 right-4 sm:bottom-6 sm:right-6 z-40 transition-all duration-300 ease-out transform ${
          showFloatingInstall
            ? 'translate-y-0 opacity-100 scale-100'
            : 'translate-y-12 opacity-0 scale-90 pointer-events-none'
        }`}
      >
        <button
          type="button"
          data-testid="btn-floating-install-app"
          onClick={() => setShowInstallModal(true)}
          className="group relative flex items-center gap-2.5 px-3.5 py-2.5 sm:px-4.5 sm:py-3 rounded-full bg-gradient-to-r from-emerald-600 via-teal-600 to-emerald-700 hover:from-emerald-500 hover:to-teal-500 text-white font-bold text-xs sm:text-sm shadow-[0_12px_28px_-5px_rgba(5,150,105,0.48)] border border-emerald-300/40 backdrop-blur-md transition-all duration-200 hover:scale-105 active:scale-95 cursor-pointer"
          title="Install Free Fundile App on Phone, Tablet or Computer"
        >
          <span className="relative flex h-2 w-2">
            <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-300 opacity-75" />
            <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-200" />
          </span>
          <span className="text-base sm:text-lg -ml-0.5">📲</span>
          <span className="flex flex-col text-left leading-tight">
            <span className="font-extrabold tracking-tight">Install Free App</span>
            <span className="text-[10px] text-emerald-200 font-medium hidden sm:inline">
              Offline &amp; Low Data
            </span>
          </span>
        </button>
      </div>

      <InstallAppModal isOpen={showInstallModal} onClose={() => setShowInstallModal(false)} />
    </div>
  );
};

export default LandingPage;
