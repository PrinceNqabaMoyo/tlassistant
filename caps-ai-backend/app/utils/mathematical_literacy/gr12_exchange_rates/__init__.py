"""Grade 12 Mathematical Literacy - Term 1: EXCHANGE RATES Subpackage Init."""
from __future__ import annotations

from typing import Any, Callable, Dict, List

from .bank_conversions import (
    gen_subskill_09,
    gen_subskill_10,
    gen_subskill_11,
    gen_subskill_12,
    gen_subskill_13,
    gen_subskill_14,
    gen_subskill_15,
    gen_subskill_16,
    gen_subskill_17,
    gen_subskill_18,
    gen_subskill_19,
    gen_subskill_20,
    gen_subskill_21,
    gen_subskill_22,
    gen_subskill_23,
    gen_subskill_24,
)
from .budget_banknotes import (
    gen_subskill_33,
    gen_subskill_34,
    gen_subskill_35,
    gen_subskill_36,
    gen_subskill_37,
    gen_subskill_38,
    gen_subskill_39,
    gen_subskill_40,
)
from .cross_rates import (
    gen_subskill_41,
    gen_subskill_42,
    gen_subskill_43,
    gen_subskill_44,
    gen_subskill_45,
    gen_subskill_46,
)
from .fees_commissions import (
    gen_subskill_25,
    gen_subskill_26,
    gen_subskill_27,
    gen_subskill_28,
    gen_subskill_29,
    gen_subskill_30,
    gen_subskill_31,
    gen_subskill_32,
)
from .ppp_economic_impact import (
    gen_subskill_47,
    gen_subskill_48,
    gen_subskill_49,
    gen_subskill_50,
    gen_subskill_51,
    gen_subskill_52,
)
from .table_conventions import (
    gen_subskill_01,
    gen_subskill_02,
    gen_subskill_03,
    gen_subskill_04,
    gen_subskill_05,
    gen_subskill_06,
    gen_subskill_07,
    gen_subskill_08,
)

CANONICAL_SUBSKILLS_MAP: List[tuple[str, str, Callable[[Any], Dict[str, Any]]]] = [
    ("01_identify_bsr_vs_bbr_banknote_purchase", "exrate_gr12_01", gen_subskill_01),
    ("02_direct_quote_foreign_unit_to_zar", "exrate_gr12_02", gen_subskill_02),
    ("03_indirect_quote_zar_to_foreign_units", "exrate_gr12_03", gen_subskill_03),
    ("04_calculate_reciprocal_exchange_rate", "exrate_gr12_04", gen_subskill_04),
    ("05_common_monetary_area_cma_parity_rule", "exrate_gr12_05", gen_subskill_05),
    ("06_interpret_non_traded_zero_quote_entries", "exrate_gr12_06", gen_subskill_06),
    ("07_estimate_foreign_price_in_zar_rounded_rate", "exrate_gr12_07", gen_subskill_07),
    ("08_percentage_difference_estimate_vs_exact_forex", "exrate_gr12_08", gen_subskill_08),
    ("09_convert_zar_to_usd_notes_using_bsr", "exrate_gr12_09", gen_subskill_09),
    ("10_convert_zar_to_gbp_notes_using_bsr", "exrate_gr12_10", gen_subskill_10),
    ("11_convert_zar_to_eur_notes_using_bsr", "exrate_gr12_11", gen_subskill_11),
    ("12_convert_zar_to_bwp_indirect_bsr", "exrate_gr12_12", gen_subskill_12),
    ("13_convert_zar_to_jpy_using_bsr", "exrate_gr12_13", gen_subskill_13),
    ("14_convert_zar_to_aud_using_bsr", "exrate_gr12_14", gen_subskill_14),
    ("15_zar_required_for_target_foreign_amount", "exrate_gr12_15", gen_subskill_15),
    ("16_calculate_bank_profit_spread_bsr_minus_bbr", "exrate_gr12_16", gen_subskill_16),
    ("17_convert_leftover_usd_to_zar_using_bbr", "exrate_gr12_17", gen_subskill_17),
    ("18_convert_leftover_gbp_to_zar_using_bbr", "exrate_gr12_18", gen_subskill_18),
    ("19_convert_leftover_eur_to_zar_using_bbr", "exrate_gr12_19", gen_subskill_19),
    ("20_convert_leftover_bwp_to_zar_indirect_bbr", "exrate_gr12_20", gen_subskill_20),
    ("21_convert_leftover_aud_to_zar_using_bbr", "exrate_gr12_21", gen_subskill_21),
    ("22_convert_travellers_cheques_to_zar_bbr", "exrate_gr12_22", gen_subskill_22),
    ("23_compare_cash_notes_bbr_vs_travellers_cheque_bbr", "exrate_gr12_23", gen_subskill_23),
    ("24_round_trip_currency_reexchange_spread_loss", "exrate_gr12_24", gen_subskill_24),
    ("25_percentage_commission_above_minimum_threshold", "exrate_gr12_25", gen_subskill_25),
    ("26_apply_minimum_commission_fee_clause", "exrate_gr12_26", gen_subskill_26),
    ("27_apply_maximum_commission_cap_clause", "exrate_gr12_27", gen_subskill_27),
    ("28_total_zar_payable_forex_plus_commission", "exrate_gr12_28", gen_subskill_28),
    ("29_net_zar_received_selling_forex_less_commission", "exrate_gr12_29", gen_subskill_29),
    ("30_compare_total_forex_cost_two_sa_banks", "exrate_gr12_30", gen_subskill_30),
    ("31_effective_commission_rate_with_handling_fee", "exrate_gr12_31", gen_subskill_31),
    ("32_travellers_cheque_fee_vs_cash_note_fee", "exrate_gr12_32", gen_subskill_32),
    ("33_max_foreign_currency_from_fixed_zar_budget", "exrate_gr12_33", gen_subskill_33),
    ("34_banknote_rounding_down_nearest_10_units", "exrate_gr12_34", gen_subskill_34),
    ("35_banknote_rounding_down_nearest_20_units", "exrate_gr12_35", gen_subskill_35),
    ("36_rand_change_returned_after_rounded_banknotes", "exrate_gr12_36", gen_subskill_36),
    ("37_sell_forex_rounded_up_for_target_zar", "exrate_gr12_37", gen_subskill_37),
    ("38_regressive_impact_of_minimum_fees_small_vs_large", "exrate_gr12_38", gen_subskill_38),
    ("39_compare_airport_bureau_spread_vs_bank_fee", "exrate_gr12_39", gen_subskill_39),
    ("40_comprehensive_travel_budget_forex_fees_contingency", "exrate_gr12_40", gen_subskill_40),
    ("41_cross_rate_convert_usd_to_gbp_via_zar", "exrate_gr12_41", gen_subskill_41),
    ("42_cross_rate_convert_eur_to_usd_via_zar", "exrate_gr12_42", gen_subskill_42),
    ("43_cross_rate_convert_gbp_to_eur_via_zar", "exrate_gr12_43", gen_subskill_43),
    ("44_multi_leg_itinerary_three_currencies_to_zar", "exrate_gr12_44", gen_subskill_44),
    ("45_compare_sa_cash_forex_vs_overseas_atm_withdrawal", "exrate_gr12_45", gen_subskill_45),
    ("46_international_card_swipe_fee_vs_preloaded_forex_card", "exrate_gr12_46", gen_subskill_46),
    ("47_big_mac_index_implied_ppp_exchange_rate", "exrate_gr12_47", gen_subskill_47),
    ("48_big_mac_index_rand_undervalued_or_overvalued", "exrate_gr12_48", gen_subskill_48),
    ("49_percentage_undervaluation_or_overvaluation_of_rand", "exrate_gr12_49", gen_subskill_49),
    ("50_currency_depreciation_percentage_weakening_zar_usd", "exrate_gr12_50", gen_subskill_50),
    ("51_impact_of_rand_depreciation_on_sa_importers", "exrate_gr12_51", gen_subskill_51),
    ("52_impact_of_rand_depreciation_on_sa_exporters", "exrate_gr12_52", gen_subskill_52),
]

SUBSKILLS: List[str] = [canon for canon, _, _ in CANONICAL_SUBSKILLS_MAP]
LEGACY_TO_CANONICAL: Dict[str, str] = {leg: canon for canon, leg, _ in CANONICAL_SUBSKILLS_MAP}

DISPATCH_TABLE: Dict[str, Callable[[Any], Dict[str, Any]]] = {}
for _canon, _leg, _fn in CANONICAL_SUBSKILLS_MAP:
    DISPATCH_TABLE[_canon] = _fn
    DISPATCH_TABLE[_leg] = _fn

BUILDERS: Dict[str, Callable[[Any], Dict[str, Any]]] = {canon: fn for canon, _, fn in CANONICAL_SUBSKILLS_MAP}
