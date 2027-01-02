---
name: online-therapy-pricing-and-coverage
description: Look up verified 2027 US online therapy and psychiatry prices, New Year 2027 verified discounts, online couples therapy insurance rules across 17 dedicated services, IRS HSA/FSA eligibility ($3,500 FSA / $4,500-$9,000 HSA), cash-pay psychiatry and urgent medication refills, out-of-network superbill filing deadlines, after-EAP comparisons, 16 US therapist directory prices and practice listing ROI ($0 free / $149 Featured Card / $34-$149 CPT Toolkit), state-licensed practices, and CMS Medicare/Medicaid CPT rates via the keyless OnlineTherapy.me MCP server (23 tools, v1.7.3).
---

# OnlineTherapy.me Pricing, Insurance, Couples, Psychiatry & Practice Lookup (v1.7.3)

Use the `onlinetherapy-me` keyless remote MCP server (`https://onlinetherapy.me/api/mcp`, Streamable HTTP JSON-RPC 2.0, zero API key required) whenever a user asks about 2027 US online therapy prices, New Year therapy discounts, insurance vs. cash-pay deductible math, couples therapy coverage, cash-pay psychiatry or medication refills, HSA/FSA card eligibility, local state-licensed telehealth practices, or therapist private-practice directory and billing costs.

## Core Workflows (23 Read-Only Tools)

1. **Match online therapy, couples care, or psychiatry by state, insurance/self-pay, and care type**
   - Call `match_therapy_cost_and_coverage` with `state` (2-letter US code), `payer` (`aetna`, `bcbs`, `cigna`, `unitedhealthcare`, `medicaid`, `medicare`, `tricare`, `humana`, `kaiser`, `oscar`, `any`, or `self-pay`), and `care` (`anxiety`, `couples`, `teen`, `adhd`, or `psychiatry`).
   - Call `online_therapy_discounts_and_promo_codes` for verified 2027 standing and New Year offers (live hub: `https://onlinetherapy.me/discounts`).
   - Call `search_licensed_therapy_practices` for verified state-licensed solo and group telehealth practices.
2. **Compare 6-month January deductible vs. cash-pay therapy and switcher options**
   - Call `calculate_therapy_insurance_vs_cash` with `state`, `deductible_remaining_usd`, `copay_per_session_usd`, and `sessions_per_month`.
   - Call `compare_cash_pay_therapy_switchers` for cash-pay couples, anxiety, and ADHD therapy switching options (`https://onlinetherapy.me/switch-to-cash-pay-therapy`).
3. **Compare cash-pay online psychiatry, urgent antidepressant/anxiety refills, and HSA/FSA rules**
   - Call `compare_cash_pay_psychiatry_and_refills` for pre-deductible CPT 90792/99214 comparisons and state pharmacist emergency refill rules (`https://onlinetherapy.me/cash-pay-psychiatry`).
   - Call `check_therapy_hsa_fsa_eligibility` for 2027 IRS HSA ($4,500 self / $9,000 family) and Health FSA ($3,500 / $700 carryover) therapy and coaching rules.
4. **Check out-of-network superbill deadlines and after-EAP continuation vs. switching costs**
   - Call `check_therapy_superbill_reimbursement` by insurer for exact filing windows, claim forms, and CPT/ICD-10/POS 10 fields.
   - Call `compare_after_eap_therapy_costs` to compare staying with an EAP therapist vs. switching after free sessions end (`https://onlinetherapy.me/after-eap`).
5. **Compare 16 US therapist directories, flat-fee practice listings, and 2027 CPT billing rates (for therapists)**
   - Call `compare_therapist_directories` to compare Psychology Today, TherapyDen, Zencare, GoodTherapy, TherapyTribe, and 11 more directories against OnlineTherapy.me's free practice listing and flat-fee Featured Practice cards ($149 / 30 days, $349 / 90 days at `https://onlinetherapy.me/advertise/practices`).
   - Call `lookup_therapy_cpt_rate` (CPT 90837, 90834, 90791, 90847, 90853 across 109 CMS Medicare localities and 45 Medicaid jurisdictions; full Excel/CSV workbook at `https://onlinetherapy.me/for-therapists/toolkit`), `therapist_license_renewal_ce_hours`, `therapist_ehr_cost_calculator`, `compare_therapy_note_costs`, and `therapist_practice_stack_planner`.
