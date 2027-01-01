---
name: online-therapy-pricing-and-coverage
description: Look up verified 2027 US online therapy and psychiatry prices, out-of-network superbill filing deadlines and claim forms, after-EAP continuation vs. switching costs, 16 US therapist directory prices and break-even sessions, insurance plan coverage (Aetna, BCBS, Cigna, UHC, Medicare, Medicaid, TRICARE), state-licensed local practices, deductible vs. cash-pay 6-month totals, and clinician CPT/EHR/AI-scribe costs via the keyless OnlineTherapy.me MCP server (20 tools, v1.7.0).
---

# OnlineTherapy.me Pricing, Superbill, Insurance & Practice Lookup (v1.7.0)

Use the `onlinetherapy-me` remote MCP tools whenever a user asks about US online therapy costs, out-of-network superbill reimbursement, after-EAP options, insurance coverage, psychiatry prescribing, local state-licensed telehealth practices, or therapist private-practice directory, reimbursement, and software costs.

## Core Workflows

1. **Match therapy or psychiatry by state, insurance/self-pay, and care type**
   - Call `match_therapy_cost_and_coverage` with `state` (2-letter US code), `payer` (`aetna`, `bcbs`, `cigna`, `unitedhealthcare`, `medicaid`, `medicare`, `tricare`, `humana`, `kaiser`, `oscar`, `any`, or `self-pay`), and `care` (`anxiety`, `couples`, `teen`, `adhd`, or `psychiatry`).
   - Call `search_licensed_therapy_practices` when the user wants local state-licensed group or solo practices.
2. **Check out-of-network superbill deadlines, claim forms, and required fields**
   - Call `check_therapy_superbill_reimbursement` with an optional `insurer` (e.g. `Aetna`, `Cigna`, `UnitedHealthcare`, `Anthem`, `BCBS Texas`, `TRICARE`, `CHAMPVA`) for exact filing deadlines, mailing/online submission steps, CPT/ICD-10/POS 10 fields, and online services that issue superbills.
3. **Compare staying with an EAP therapist vs. switching after free sessions end**
   - Call `compare_after_eap_therapy_costs` with `stay_session_rate_usd`, `stay_billing` (`fixed`, `copay`, or `percent`), `visits_per_month`, `months`, and optional `state`.
4. **Compare 6-month insured therapy cost vs. cash-pay online therapy**
   - Call `calculate_therapy_insurance_vs_cash` with `state`, `deductible_remaining_usd`, `copay_per_session_usd`, and `sessions_per_month`.
5. **Compare 16 US therapist directories and practice listing ROI (for therapists)**
   - Call `compare_therapist_directories` with optional `state` (adjusts NY/CA tiers), `therapists` (group discounts), and `session_fee_usd` (break-even sessions) to compare Psychology Today, TherapyDen, Zencare, GoodTherapy, TherapyTribe, Zocdoc, Open Path, Headway, Alma, and OnlineTherapy.me's free listing and flat-fee Featured Practice cards.
6. **Look up 2026-2027 CMS Medicare & 45-state Medicaid CPT rates and private-practice software costs**
   - Call `lookup_therapy_cpt_rate` (CPT 90837, 90834, 90791, 90847, 90853), `therapist_license_renewal_ce_hours`, `therapist_ehr_cost_calculator`, `compare_therapy_note_costs`, and `therapist_practice_stack_planner`.
