import {
  BarChart3,
  BookOpen,
  Briefcase,
  Calculator,
  Coins,
  Compass,
  Dna,
  FlaskConical,
  LayoutGrid,
  Leaf,
} from 'lucide-react';

/**
 * Shared Single-Source Learner Hub Configuration across:
 * - Desktop Web & Installed Desktop PWA (`TodaysDeskView.jsx`, `DesktopCommandRail.jsx`)
 * - Mobile Web & Installed Android/iOS WebAPK (`MobileWebApkView.jsx`)
 *
 * Guarantees that every curriculum default, icon set, and task-resolution rule
 * stays 100% synchronized across all form factors.
 */
export const SUBJECT_ICON_MAP = {
  desk: LayoutGrid,
  accounting: BarChart3,
  mathematics: Calculator,
  technical_mathematics: Compass,
  mathematical_literacy: BookOpen,
  physical_sciences: FlaskConical,
  life_sciences: Dna,
  business_studies: Briefcase,
  ems: Coins,
  natural_sciences: Leaf,
};

export function normalizeSubjectTabId(id) {
  if (!id) return 'desk';
  const clean = String(id).toLowerCase().trim();
  if (clean === 'maths' || clean === 'mathematics') return 'mathematics';
  if (clean === 'mathslit' || clean === 'maths_lit' || clean === 'mathematical_literacy') return 'mathematical_literacy';
  if (clean === 'physics' || clean === 'physical_sciences') return 'physical_sciences';
  if (clean === 'business' || clean === 'business_studies') return 'business_studies';
  if (clean === 'lifesci' || clean === 'life_sciences') return 'life_sciences';
  if (clean === 'techmaths' || clean === 'technical_mathematics') return 'technical_mathematics';
  if (clean === 'ems') return 'ems';
  if (clean === 'natsci' || clean === 'natural_sciences') return 'natural_sciences';
  if (clean === 'accounting') return 'accounting';
  return clean || 'desk';
}

/**
 * Returns the authentic Term 1 curriculum topic title matching `caps_term_registry_data.json`.
 */
export function getCanonicalDefaultTopic(subjectId, grade = 10) {
  const s = normalizeSubjectTabId(subjectId);
  const g = Number(grade) || 10;

  if (s === 'accounting') {
    if (g === 12) return 'Companies: unique transactions';
    if (g === 11) return 'Reconciliations';
    return 'Financial accounting of a sole trader';
  }
  if (s === 'mathematics') {
    if (g <= 9) return 'Whole numbers';
    if (g === 12) return 'Patterns, sequences, series';
    if (g === 11) return 'Exponents and surds';
    return 'Algebraic expressions';
  }
  if (s === 'technical_mathematics') {
    if (g === 12) return 'Complex numbers';
    if (g === 11) return 'Exponents and surds';
    return 'Algebraic expressions';
  }
  if (s === 'mathematical_literacy') {
    return 'Conversions and time';
  }
  if (s === 'physical_sciences') {
    if (g === 12) return 'Momentum and impulse';
    if (g === 11) return 'Vectors in two dimensions';
    return 'Transverse pulses on a string or spring';
  }
  if (s === 'life_sciences') {
    if (g === 12) return 'DNA: The code of life';
    if (g === 11) return 'Biodiversity and classification of microorganisms';
    return 'The chemistry of life';
  }
  if (s === 'business_studies') {
    if (g === 12) return 'Impact of recent legislation on businesses';
    if (g === 11) return 'Influences on business environments';
    return 'Micro environment';
  }
  if (s === 'ems') {
    if (g === 9) return 'Cash Receipts Journal and Cash Payments Journal (sole trader)';
    if (g === 8) return 'The economy: government';
    return 'The economy: history of money';
  }
  if (s === 'natural_sciences') {
    if (g === 9) return 'Cells as the basic units of life';
    if (g === 8) return 'Photosynthesis and respiration';
    return 'The biosphere';
  }
  return 'Algebraic expressions';
}

/**
 * Resolves real assigned educator tasks without injecting fake demo homework onto real students.
 */
export function resolveLearnerAssignedTasks(currentUser, storeState, isIndependent = false) {
  if (isIndependent) return [];
  const explicitUserTasks = currentUser?.assignedTasks;
  if (Array.isArray(explicitUserTasks)) return explicitUserTasks;
  const storeTasks = storeState?.currentUser?.assignedTasks;
  if (Array.isArray(storeTasks)) return storeTasks;
  return [];
}
