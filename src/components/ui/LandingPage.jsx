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
} from 'lucide-react';
import FundileLogo from './FundileLogo';
import DemandCaptureForm from './DemandCaptureForm';
import ScrollReveal from './landing/ScrollReveal';
import WorkspaceSimuLearnShowcase from './landing/WorkspaceSimuLearnShowcase';
import PerspectiveShowcase from './landing/PerspectiveShowcase';
import InstallAppModal from './InstallAppModal';
import {
  HERO_COPY,
  PROOF_STRIP_METRICS,
  HIDDEN_CURRICULUM,
  NATIONAL_CURRICULUM_ALIGNMENT,
  PRICING_COPY,
  FAQ,
} from '../../app/constants/landingCopy';

const LANDING_V7_STYLES = `
  .text-brand-gradient {
    background: linear-gradient(90deg, #13519C 0%, #1D68C4 46%, #FF9100 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    color: transparent;
  }
  .ambient-bloom-hero {
    background:
      radial-gradient(48% 42% at 20% 18%, rgba(19, 81, 156, 0.065) 0%, transparent 72%),
      radial-gradient(44% 40% at 82% 22%, rgba(255, 145, 0, 0.075) 0%, transparent 70%);
  }
  .ambient-bloom-stage {
    background:
      radial-gradient(50% 45% at 15% 45%, rgba(19, 81, 156, 0.06) 0%, transparent 72%),
      radial-gradient(46% 45% at 88% 55%, rgba(255, 145, 0, 0.07) 0%, transparent 72%);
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
    background: linear-gradient(116deg, #0B3470 0%, #13519C 58%, #1B67B8 100%);
  }
  .royal-chapter-band::before {
    content: "";
    position: absolute;
    width: 580px;
    height: 580px;
    border-radius: 50%;
    border: 1px solid rgba(255, 255, 255, 0.11);
    right: -200px;
    top: -230px;
    box-shadow: 0 0 0 56px rgba(255, 255, 255, 0.025), 0 0 0 116px rgba(255, 255, 255, 0.02);
    pointer-events: none;
  }
  .royal-chapter-band::after {
    content: "";
    position: absolute;
    width: 340px;
    height: 340px;
    border-radius: 50%;
    background: rgba(255, 145, 0, 0.14);
    filter: blur(24px);
    left: -130px;
    bottom: -170px;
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
    background-color: #13519C;
    vertical-align: -0.15em;
    margin-left: 2px;
    animation: caretBlink 0.9s infinite;
  }
  @keyframes submitClickPulse {
    0%, 55% { transform: scale(1); box-shadow: 0 2px 8px rgba(19, 81, 156, 0.22); }
    68% { transform: scale(0.96); box-shadow: 0 0 0 6px rgba(255, 145, 0, 0.28); }
    82%, 100% { transform: scale(1); box-shadow: 0 4px 14px rgba(19, 81, 156, 0.30); }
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

const LandingPage = ({ onGetStarted, onSignIn, onViewSubscription, onNavigatePrivacy }) => {
  const [showInstallModal, setShowInstallModal] = useState(false);
  const [activePerspective, setActivePerspective] = useState('learners');
  const [openFaqIdx, setOpenFaqIdx] = useState(0);
  const [isScrolled, setIsScrolled] = useState(false);
  const [showFloatingInstall, setShowFloatingInstall] = useState(false);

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
  const primaryCtaLabel = isDirectAuthMode ? 'Create Account' : HERO_COPY.primaryCta;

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
      className="relative min-h-screen bg-white text-slate-800 font-sans antialiased selection:bg-[#13519C]/15 selection:text-[#13519C] overflow-x-hidden"
    >
      <style>{LANDING_V7_STYLES}</style>

      {/* ===================================================================== */}
      {/* FLOATING TOP HEADER + OPTION C BORDERLESS FROSTED SCROLL VEIL         */}
      {/* Mobile (<640px): Flush-left Logo + Sign in + compact Free trial       */}
      {/* Desktop (>=640px): Flush-left 2x Logo + Pricing + Sign in + 2-wk CTA  */}
      {/* ===================================================================== */}
      <header id="floating-header" className="fixed top-0 left-0 right-0 z-40 pointer-events-none">
        <div
          id="header-scroll-veil"
          data-testid="header-scroll-veil"
          className={`header-scroll-veil absolute inset-x-0 top-0 h-28 sm:h-32 ${
            isScrolled ? 'is-scrolled' : ''
          }`}
        />

        <div className="relative z-10 w-full px-3.5 sm:px-8 pt-3 sm:pt-4 flex items-center justify-between gap-2">
          <button
            type="button"
            aria-label="Fundile home"
            onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
            className="text-[#13519C] flex items-center pointer-events-auto -ml-1 sm:-ml-2 shrink-0 cursor-pointer"
          >
            <FundileLogo
              viewBox="112 15 2010 710"
              wordmarkColor="#13519C"
              className="h-12 sm:h-16 md:h-20 w-auto transition-transform duration-200"
              style={{
                transform: isScrolled ? 'scale(0.92)' : 'scale(1)',
                transformOrigin: 'left center',
              }}
            />
          </button>

          <div className="flex items-center gap-1.5 sm:gap-3 pointer-events-auto shrink-0">
            <button
              type="button"
              data-testid="btn-landing-pricing"
              onClick={() => scrollToSection('pricing')}
              className="hidden sm:inline-flex items-center justify-center rounded-xl px-4 py-2.5 text-sm font-semibold text-slate-600 hover:text-[#13519C] hover:bg-[#F4F8FD]/80 transition whitespace-nowrap cursor-pointer"
            >
              Pricing
            </button>

            <button
              type="button"
              data-testid="btn-landing-signin"
              onClick={onSignIn}
              className="inline-flex items-center justify-center rounded-xl border border-slate-200/90 bg-white/95 backdrop-blur-md px-3 py-2 sm:px-5 sm:py-2.5 text-xs sm:text-sm font-semibold text-[#13519C] shadow-xs hover:bg-[#F4F8FD] hover:border-[#13519C]/30 transition whitespace-nowrap cursor-pointer"
            >
              Sign in
            </button>

            <button
              type="button"
              data-testid="btn-landing-signup"
              onClick={onGetStarted}
              className="bg-[#FF9100] hover:brightness-95 text-white px-3.5 py-2 sm:px-4.5 sm:py-2 rounded-xl shadow-[0_6px_20px_rgba(255,145,0,0.36)] transition-all duration-200 hover:scale-105 active:scale-95 text-center leading-tight flex flex-col items-center justify-center shrink-0 whitespace-nowrap cursor-pointer"
            >
              {isDirectAuthMode ? (
                <span className="text-xs sm:text-sm font-extrabold tracking-tight">
                  Create Account
                </span>
              ) : (
                <>
                  <span className="sm:hidden text-xs font-extrabold tracking-tight">
                    Free trial
                  </span>
                  <span className="hidden sm:block text-xs font-semibold text-amber-100 tracking-tight leading-tight">
                    Start 2-week
                  </span>
                  <span className="hidden sm:block text-sm font-extrabold tracking-tight leading-tight">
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
        {/* 1. HERO STAGE: Continuous Daylight Canvas + Upward Slot Machine       */}
        {/* ===================================================================== */}
        <section
          id="learner-screen-top"
          className="relative overflow-hidden ambient-bloom-hero pt-32 sm:pt-40 pb-14 scroll-mt-28"
        >
          <div className="relative max-w-5xl mx-auto px-6 text-center">
            <h1
              style={{ fontFamily: 'Afacad, sans-serif' }}
              className="font-bold tracking-tight text-[#0B2E5A]"
            >
              <span className="block text-xl sm:text-3xl xl:text-4xl font-semibold text-[#13519C] leading-tight">
                {HERO_COPY.leadLine}
              </span>

              <span className="block text-4xl sm:text-5xl xl:text-6xl mt-2 leading-[1.15]">
                {HERO_COPY.titlePrefix}
              </span>

              <span
                className="block overflow-hidden text-4xl sm:text-5xl xl:text-6xl mt-0.5 mx-auto"
                style={{ height: '1.15em', lineHeight: '1.15' }}
                aria-live="polite"
                aria-label={SLOT_ITEMS[slotIdx]}
              >
                <span
                  className="block"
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
                    return (
                      <span
                        key={`${item}-${i}`}
                        className={`block ${
                          isEverySubject ? 'text-[#13519C]' : 'text-[#FF9100]'
                        }`}
                        style={{ height: '1.15em', lineHeight: '1.15' }}
                      >
                        {item}
                      </span>
                    );
                  })}
                </span>
              </span>

              <span className="block text-2xl sm:text-3xl xl:text-4xl font-bold mt-3 text-brand-gradient">
                {HERO_COPY.tagline}
              </span>
            </h1>

            <p className="mt-5 text-base sm:text-lg text-slate-600 max-w-2xl mx-auto leading-relaxed font-medium">
              {HERO_COPY.summary}
            </p>

            {/* Primary Actions */}
            <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-3.5">
              <button
                type="button"
                data-testid="btn-hero-primary-cta"
                onClick={onGetStarted}
                className="w-full sm:w-auto rounded-full bg-[#FF9100] px-8 py-3.5 text-base font-semibold text-white shadow-[0_14px_34px_-8px_rgba(255,145,0,0.48)] hover:brightness-95 transition transform hover:-translate-y-0.5 cursor-pointer"
              >
                {primaryCtaLabel}
              </button>

              <button
                type="button"
                data-testid="btn-landing-how-it-works"
                onClick={() => scrollToSection('glimpse')}
                className="w-full sm:w-auto rounded-full border border-slate-200 bg-white/90 px-7 py-3.5 text-base font-semibold text-[#13519C] hover:bg-[#F4F8FD] hover:border-[#13519C]/30 transition shadow-xs cursor-pointer"
              >
                {HERO_COPY.secondaryCta}
              </button>
            </div>

            <p className="mt-4 text-xs sm:text-sm text-slate-500">
              {!isDirectAuthMode && <>{HERO_COPY.trialNote} · </>}
              <button
                type="button"
                data-testid="hero-pricing-anchor"
                onClick={() => scrollToSection('pricing')}
                className="font-semibold text-[#13519C] underline decoration-[#13519C]/35 underline-offset-4 hover:decoration-[#13519C] cursor-pointer"
              >
                {HERO_COPY.pricingAnchorLabel}
              </button>{' '}
              · {HERO_COPY.alignmentBadge}
            </p>
          </div>
        </section>

        {/* ===================================================================== */}
        {/* 2. INSTITUTIONAL SCALE & ENGINEERING CREDIBILITY STRIP                */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.05}>
          <section id="proof-strip" className="py-6 px-6">
            <div className="max-w-5xl mx-auto rounded-2xl border border-slate-200/80 bg-white/90 shadow-[0_16px_45px_-28px_rgba(11,46,90,0.16)] px-6 py-5">
              <div className="grid grid-cols-2 lg:grid-cols-4 gap-6 lg:gap-0 lg:divide-x lg:divide-slate-100 text-center">
                {PROOF_STRIP_METRICS.map((metric) => (
                  <div key={metric.value} className="px-3">
                    <div
                      style={{ fontFamily: 'Afacad, sans-serif' }}
                      className={`text-3xl sm:text-4xl font-bold tracking-tight ${metric.accentClass}`}
                    >
                      {metric.value}
                    </div>
                    <div className="mt-0.5 text-xs text-slate-500 font-medium">
                      {metric.caption}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 3. CENTERPIECE: 5-BEAT UNIVERSALWORKSPACE + VERDICT/MEMO SIMULEARN    */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section
            id="glimpse"
            className="relative py-20 px-4 sm:px-6 ambient-bloom-stage scroll-mt-28"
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
        {/* 5. ROYAL BRAND BLUE CHAPTER BAND: WHY A PERSONAL LMS WINS             */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section
            id="why-fundile"
            className="royal-chapter-band py-24 px-6 my-6 scroll-mt-28 text-white"
          >
            <div className="relative z-10 max-w-6xl mx-auto">
              <div className="max-w-3xl">
                <p className="text-xs sm:text-sm font-bold uppercase tracking-[0.18em] text-[#FFB64D]">
                  {HIDDEN_CURRICULUM.eyebrow}
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-3 text-4xl sm:text-5xl font-bold text-white tracking-tight leading-[1.08]"
                >
                  {HIDDEN_CURRICULUM.title}
                </h2>
                <p className="mt-4 text-base text-blue-100 leading-relaxed">
                  {HIDDEN_CURRICULUM.body}
                </p>
              </div>

              <div className="mt-12 grid gap-6 md:grid-cols-2">
                {/* The Old Way */}
                <div className="rounded-[28px] bg-white/10 backdrop-blur-sm p-8 border border-white/15">
                  <div className="flex items-center gap-3 mb-5">
                    <div className="w-10 h-10 rounded-xl bg-white/10 text-rose-200 flex items-center justify-center border border-white/15">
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
                  <ul className="space-y-3.5 text-sm text-blue-100">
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
                <div className="rounded-[28px] bg-white text-slate-800 p-8 border-2 border-[#FF9100]/70 shadow-[0_28px_70px_-20px_rgba(3,20,48,0.4)]">
                  <div className="flex items-center gap-3 mb-5">
                    <div className="w-10 h-10 rounded-xl bg-[#FFF6EB] text-[#FF9100] flex items-center justify-center border border-[#FF9100]/25">
                      <CheckCircle2 className="w-5 h-5" />
                    </div>
                    <div>
                      <p className="text-xs font-bold uppercase tracking-wider text-[#FF9100]">
                        The Fundile Way
                      </p>
                      <h3
                        style={{ fontFamily: 'Afacad, sans-serif' }}
                        className="text-2xl font-bold text-[#0B2E5A] leading-tight"
                      >
                        {HIDDEN_CURRICULUM.fundileWayTitle}
                      </h3>
                    </div>
                  </div>
                  <ul className="space-y-3.5 text-sm text-slate-700">
                    {HIDDEN_CURRICULUM.fundileWayPoints.map((pt) => (
                      <li key={pt.lead} className="flex items-start gap-3">
                        <span className="text-emerald-600 font-bold mt-0.5">✓</span>
                        <span>
                          <strong>{pt.lead}</strong> {pt.detail}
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
                  <p className="text-xs sm:text-sm font-semibold uppercase tracking-[0.18em] text-[#13519C]">
                    {NATIONAL_CURRICULUM_ALIGNMENT.eyebrow}
                  </p>
                  <h2
                    style={{ fontFamily: 'Afacad, sans-serif' }}
                    className="mt-3 text-4xl sm:text-5xl font-bold text-[#0B2E5A] tracking-tight leading-[1.08]"
                  >
                    {NATIONAL_CURRICULUM_ALIGNMENT.title}
                  </h2>
                  <p className="mt-4 text-sm sm:text-base text-slate-600 leading-relaxed">
                    {NATIONAL_CURRICULUM_ALIGNMENT.intro}
                  </p>
                </div>

                <div className="lg:col-span-7 grid gap-5 sm:grid-cols-3">
                  {NATIONAL_CURRICULUM_ALIGNMENT.cards.map((card) => {
                    const iconWrap =
                      card.key === 'public'
                        ? 'bg-[#F4F8FD] text-[#13519C]'
                        : card.key === 'independent'
                        ? 'bg-[#FFF6EB] text-[#FF9100]'
                        : 'bg-emerald-50 text-emerald-700';
                    return (
                      <div
                        key={card.key}
                        className="rounded-2xl border border-slate-200 bg-white p-6 shadow-xs hover:shadow-md transition"
                      >
                        <div
                          className={`w-9 h-9 rounded-xl flex items-center justify-center mb-4 ${iconWrap}`}
                        >
                          {card.key === 'public' && <Landmark className="w-4.5 h-4.5" />}
                          {card.key === 'independent' && <ShieldCheck className="w-4.5 h-4.5" />}
                          {card.key === 'home' && <Home className="w-4.5 h-4.5" />}
                        </div>
                        <h3
                          style={{ fontFamily: 'Afacad, sans-serif' }}
                          className="text-xl font-bold text-[#0B2E5A]"
                        >
                          {card.title}
                        </h3>
                        <p className="mt-2 text-xs sm:text-sm text-slate-600 leading-relaxed">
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
          <section id="pricing" className="py-20 px-6 scroll-mt-28">
            <div className="max-w-5xl mx-auto">
              <div className="text-center max-w-2xl mx-auto">
                <p className="text-xs sm:text-sm font-semibold uppercase tracking-[0.18em] text-[#13519C]">
                  {PRICING_COPY.eyebrow}
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-3 text-4xl sm:text-5xl font-bold text-[#0B2E5A] tracking-tight leading-[1.08]"
                >
                  {PRICING_COPY.titleLead}
                  <br />
                  <span className="text-brand-gradient">{PRICING_COPY.titleHighlight}</span>
                </h2>
                <p className="mt-4 text-sm sm:text-base text-slate-500">{PRICING_COPY.anchor}</p>
              </div>

              <div className="mt-14 grid gap-6 md:grid-cols-3 items-stretch">
                {PRICING_COPY.tiers.map((tier) => {
                  const isFeatured = Boolean(tier.featured);
                  const badgeCls =
                    tier.key === 'monthly'
                      ? 'bg-[#F4F8FD] text-[#13519C]'
                      : tier.key === 'term'
                      ? 'bg-[#FFF6EB] text-[#FF9100]'
                      : 'bg-emerald-50 text-emerald-700';

                  return (
                    <div
                      key={tier.key}
                      data-testid={`pricing-card-${tier.key}`}
                      className={
                        isFeatured
                          ? 'rounded-3xl bg-white p-8 border-2 border-[#13519C] relative shadow-[0_24px_60px_-24px_rgba(19,81,156,0.28)] flex flex-col justify-between md:-translate-y-1.5'
                          : 'rounded-3xl bg-white p-8 border border-slate-200 shadow-xs hover:shadow-md transition flex flex-col justify-between'
                      }
                    >
                      {tier.ribbon && (
                        <span className="absolute -top-3.5 left-8 rounded-full bg-[#FF9100] px-4 py-1 text-xs font-bold text-white shadow-sm">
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
                            className={`text-sm font-bold ${
                              isFeatured ? 'text-[#FF9100]' : 'text-[#13519C]'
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
                              isFeatured ? 'text-[#13519C]' : 'text-[#0B2E5A]'
                            }`}
                          >
                            {tier.price}
                          </span>
                          <span className="text-slate-400"> {tier.cadence}</span>
                        </p>

                        <p className="mt-2 text-xs sm:text-sm text-slate-500">{tier.summary}</p>

                        <ul className="mt-6 pt-6 border-t border-slate-100 space-y-2.5 text-xs sm:text-sm text-slate-700">
                          {tier.features.map((feat, idx) => (
                            <li key={feat} className="flex items-start gap-2">
                              <Check
                                className={`w-4 h-4 shrink-0 mt-0.5 ${
                                  isFeatured ? 'text-[#FF9100]' : 'text-emerald-600'
                                }`}
                              />
                              <span>{idx === 0 && tier.key !== 'monthly' ? <strong>{feat}</strong> : feat}</span>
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
                            ? 'mt-8 w-full rounded-full bg-[#FF9100] py-3 text-center text-sm font-bold text-white shadow-[0_10px_25px_-6px_rgba(255,145,0,0.45)] hover:brightness-95 transition cursor-pointer'
                            : 'mt-8 w-full rounded-full border border-slate-200 py-3 text-center text-sm font-semibold text-[#13519C] hover:bg-[#F4F8FD] transition cursor-pointer'
                        }
                      >
                        {isDirectAuthMode ? tier.directCta : tier.cta}
                      </button>
                    </div>
                  );
                })}
              </div>

              {/* Schools & SGB Institutional Card */}
              <div className="mt-10 rounded-3xl border border-[#13519C]/20 bg-gradient-to-r from-[#F4F8FD] via-white to-[#FFF6EB] p-6 sm:p-8 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-5 shadow-xs">
                <div className="space-y-1.5 max-w-2xl">
                  <div className="flex items-center gap-2">
                    <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold uppercase tracking-wider bg-[#13519C] text-white">
                      {PRICING_COPY.schools.badge}
                    </span>
                    <span className="text-sm font-bold text-[#0B2E5A]">
                      {PRICING_COPY.schools.title}
                    </span>
                  </div>
                  <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
                    {PRICING_COPY.schools.body}
                  </p>
                </div>
                <a
                  href={PRICING_COPY.schools.href}
                  className="shrink-0 inline-flex items-center justify-center rounded-full bg-[#13519C] hover:bg-[#0B2E5A] text-white px-6 py-3 text-xs sm:text-sm font-bold transition shadow-sm whitespace-nowrap"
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
                <p className="text-xs sm:text-sm font-semibold uppercase tracking-[0.18em] text-[#13519C]">
                  {FAQ.eyebrow}
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-2 text-3xl sm:text-4xl font-bold text-[#0B2E5A] tracking-tight"
                >
                  {FAQ.title}
                </h2>
              </div>

              <div className="divide-y divide-slate-200/80 border-t border-b border-slate-200/80">
                {FAQ.items.map((item, idx) => {
                  const isOpen = openFaqIdx === idx;
                  return (
                    <div key={item.q} className="py-4">
                      <button
                        type="button"
                        aria-expanded={isOpen}
                        onClick={() => setOpenFaqIdx(isOpen ? -1 : idx)}
                        className="w-full flex items-center justify-between gap-4 text-left cursor-pointer py-1"
                      >
                        <span className="text-sm sm:text-base font-semibold text-[#0B2E5A]">
                          {item.q}
                        </span>
                        <ChevronDown
                          className={`w-5 h-5 text-[#13519C] shrink-0 transition-transform duration-200 ${
                            isOpen ? 'rotate-180' : ''
                          }`}
                        />
                      </button>
                      {isOpen && (
                        <p className="pt-2.5 pb-1 text-xs sm:text-sm text-slate-600 leading-relaxed">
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
            <DemandCaptureForm isLightPalette={true} />
          </section>
        </ScrollReveal>

        {/* ===================================================================== */}
        {/* 8C. ROYAL BRAND BLUE CLOSING CTA BANNER                               */}
        {/* ===================================================================== */}
        <ScrollReveal delay={0.08}>
          <section id="final-cta" className="px-4 sm:px-6 pt-6 pb-8">
            <div className="max-w-6xl mx-auto royal-chapter-band rounded-[32px] px-6 py-16 sm:py-20 text-center text-white shadow-[0_28px_75px_-28px_rgba(11,46,90,0.38)]">
              <div className="relative z-10 max-w-2xl mx-auto">
                <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#FFB64D]">
                  Your Next Step Starts Here
                </p>
                <h2
                  style={{ fontFamily: 'Afacad, sans-serif' }}
                  className="mt-3 text-3xl sm:text-5xl font-bold tracking-tight text-white leading-[1.08]"
                >
                  The future belongs to learners who own their learning.
                </h2>
                <p className="mt-4 text-sm sm:text-base text-blue-100 leading-relaxed">
                  Start your 2-week free trial today—all 9 subjects across Grades 7–12 included, no
                  card required. Plans from R80/month.
                </p>
                <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-3.5">
                  <button
                    type="button"
                    onClick={onGetStarted}
                    className="w-full sm:w-auto rounded-full bg-[#FF9100] hover:brightness-95 px-8 py-3.5 text-base font-bold text-white shadow-[0_14px_34px_-8px_rgba(255,145,0,0.5)] transition transform hover:-translate-y-0.5 cursor-pointer"
                  >
                    {isDirectAuthMode ? 'Create Account →' : 'Start your 2-week free trial →'}
                  </button>
                  <button
                    type="button"
                    onClick={() => scrollToSection('pricing')}
                    className="w-full sm:w-auto rounded-full border border-white/25 bg-white/10 hover:bg-white/20 px-7 py-3.5 text-base font-semibold text-white transition cursor-pointer"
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
      {/* 9. STREAMLINED FOOTER                                                 */}
      {/* ===================================================================== */}
      <footer className="mt-16 border-t border-slate-200 pt-12 pb-8 px-6">
        <div className="max-w-6xl mx-auto">
          <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-8 mb-10">
            <div className="space-y-4">
              <FundileLogo
                viewBox="112 15 2010 710"
                wordmarkColor="#13519C"
                className="h-12 sm:h-14 w-auto"
              />

              <div className="flex flex-wrap items-center gap-3 pt-1">
                <span className="inline-flex items-center px-2.5 py-1 rounded-md bg-emerald-50 text-emerald-800 text-[11px] font-semibold border border-emerald-200">
                  <ShieldCheck className="w-3.5 h-3.5 mr-1 text-emerald-600" />
                  POPIA Compliant (Sec 35)
                </span>
                <span className="inline-flex items-center px-2.5 py-1 rounded-md bg-blue-50 text-[#13519C] text-[11px] font-semibold border border-blue-200">
                  <Check className="w-3.5 h-3.5 mr-1 text-[#FF9100]" />
                  100% National Standard
                </span>
              </div>

              <div className="pt-1">
                <button
                  type="button"
                  data-testid="btn-footer-install-app"
                  onClick={() => setShowInstallModal(true)}
                  className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-[#13519C] hover:bg-blue-800 text-white text-xs font-bold transition shadow-xs cursor-pointer border border-[#13519C]/30"
                >
                  <span>📲 Install App on Mobile &amp; Desktop</span>
                </button>
              </div>
            </div>

            <div>
              <h4 className="text-xs font-bold uppercase tracking-wider text-slate-900 mb-3">
                Institutional &amp; Legal
              </h4>
              <ul className="space-y-2 text-xs text-slate-600">
                <li>
                  <a
                    href="mailto:info@fundile.com"
                    className="hover:text-[#13519C] transition flex items-center gap-1.5"
                  >
                    <Mail className="w-3.5 h-3.5 text-slate-400" /> info@fundile.com
                  </a>
                </li>
                <li>
                  <a
                    href="mailto:info@fundile.com?subject=School%20Pricing%20%26%20Institutional%20Inquiry"
                    className="hover:text-[#13519C] transition flex items-center gap-1.5 font-semibold text-[#13519C]"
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
                    className="hover:text-[#13519C] transition flex items-center gap-1.5 cursor-pointer text-left"
                  >
                    <ShieldCheck className="w-3.5 h-3.5 text-slate-400" /> Privacy Policy (POPIA)
                  </button>
                </li>
                <li>
                  <button
                    type="button"
                    onClick={() => window.scrollTo({ top: 0, behavior: 'smooth' })}
                    className="hover:text-[#13519C] transition cursor-pointer"
                  >
                    Back to Top
                  </button>
                </li>
              </ul>
            </div>
          </div>

          <div className="border-t border-slate-200 pt-6 flex flex-col sm:flex-row items-center justify-between gap-4 text-slate-500 text-xs">
            <div>
              © {new Date().getFullYear()} Fundile. All rights reserved. 100% Aligned with South
              African National Curriculum Standards.
            </div>
            <div className="text-slate-400 text-[11px]">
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
          className="group relative flex items-center gap-2.5 px-3.5 py-2.5 sm:px-4.5 sm:py-3 rounded-full bg-gradient-to-r from-emerald-600 via-teal-600 to-emerald-700 hover:from-emerald-500 hover:to-teal-500 text-white font-bold text-xs sm:text-sm shadow-[0_10px_25px_-5px_rgba(5,150,105,0.45)] border border-emerald-300/40 backdrop-blur-md transition-all duration-200 hover:scale-105 active:scale-95 cursor-pointer"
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

      {/* Direct Device Install Modal (PWA & WebAPK) */}
      <InstallAppModal isOpen={showInstallModal} onClose={() => setShowInstallModal(false)} />
    </div>
  );
};

export default LandingPage;
