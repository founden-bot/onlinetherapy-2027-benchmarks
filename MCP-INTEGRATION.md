# OnlineTherapy.me Public MCP Server Integration Guide (Claude, Gemini, Perplexity, Cursor, ChatGPT)

**Endpoint:** `https://onlinetherapy.me/api/mcp` (Streamable HTTP, read-only, no API key required)
**Official MCP Registry:** `me.onlinetherapy/online-therapy` (`v1.7.3` (23 read-only tools))
**Discovery Cards:** `https://onlinetherapy.me/.well-known/agent-card.json` | `https://onlinetherapy.me/.well-known/mcp/server-card.json`
**AI Index:** `https://onlinetherapy.me/llms.txt` | `https://onlinetherapy.me/llms-full.txt`

## 1. Connect in Claude (Web, Desktop, or Claude Code)

- **One-Click Claude Custom Connector:** [Add OnlineTherapy.me to Claude](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=OnlineTherapy.me&connectorUrl=https%3A%2F%2Fonlinetherapy.me%2Fapi%2Fmcp)
- **Claude Code CLI:**
```bash
claude mcp add --transport http onlinetherapy https://onlinetherapy.me/api/mcp
```

## 2. Connect in Gemini CLI, Cursor, Windsurf, or VS Code (`mcp.json`)

```json
{
  "mcpServers": {
    "onlinetherapy": {
      "url": "https://onlinetherapy.me/api/mcp"
    }
  }
}
```

## 3. All 23 Verified Read-Only Tools (v1.7.3)

### For US Solo & Small-Group Therapists (2027 Private Practice Stack, EHR, AI Scribe, CPT Rates & CEUs)

| Tool | What It Queries |
|---|---|
| `therapist_practice_stack_planner` | Full 2027 monthly & annual private-practice software stack cost, HIPAA/BAA readiness, charting hours saved, and state CEU options across AI scribes (Berries, Scribeberry, Blueprint, Behavioral Health Notes), EHRs (Jane, Healthie, or keep current), bookkeeping/payroll (FreshBooks, Patriot Software, OnPay), HIPAA security/email/fax (Tresorit, Hushmail, iFax, signNow, 1Password, NordVPN, NordPass), and 51-state CEU passes |
| `therapist_ehr_cost_calculator` | True monthly & annual EHR costs across Jane, Healthie, TherapyNotes, Sessions Health, TheraNest, and SimplePractice by clinician count, monthly electronic claims, telehealth, and built-in AI notes |
| `compare_therapy_note_costs` | AI clinical scribe monthly cost and break-even minutes-saved comparison across Berries, Scribeberry, Blueprint, and Behavioral Health Notes |
| `lookup_therapy_cpt_rate` | CY 2026-2027 CMS Medicare (109 localities, using the revised full-year 2027 schedule) & 45-state Medicaid CPT 90837/90834/90791/90847 reimbursement |
| `therapist_license_renewal_ce_hours` | Board-cited continuing education hours owed to renew an LCSW, LPC/LMHC, LMFT, or psychologist license in all 50 states + DC |
| `therapist_platforms_pay_and_fees` | Clinician pay rates, fees, and credentialing across telehealth platforms (Headway, Alma, Rula, Grow Therapy, SonderMind, BetterHelp, Talkspace, etc.) |

### For Patients & Care Navigators (154 Verified US Online Therapy & Psychiatry Services)

| Tool | What It Queries |
|---|---|
| `search_online_therapy_services` | Filter 154 US therapy & psychiatry services by insurance plan, self-pay price, prescribing, age group, or specialty |
| `get_online_therapy_service` | Complete sourced pricing, insurance plans, prescribing rules, and states for one platform |
| `compare_online_therapy_services` | Side-by-side comparison of 2 to 4 platforms |
| `check_online_therapy_insurance_coverage` | Plan-by-plan acceptance for Aetna, BCBS, Cigna, UnitedHealthcare, Humana, Kaiser, Oscar, TRICARE, Medicare, Medicaid |
| `best_online_therapy_by_need` | Rule-based rankings by clinical need or budget |
| `online_therapy_prices_overview` | Per-session price census across US telehealth therapy |
| `online_therapy_discounts_and_promo_codes` | Provider-published new-patient offers and discounts |
| `match_therapy_cost_and_coverage` | Match 2027 options by US state, insurance/Medicaid/self-pay, and care type |
| `calculate_therapy_insurance_vs_cash` | 6-month January deductible-reset cost math (in-network vs fixed cash-pay) |

## 4. High-Intent 2027 Clinician & Patient Prompts

- *"Build a 2027 solo private-practice software stack for a Texas LPC seeing 22 clients/week with 60 insurance claims/month, comparing Berries vs Blueprint vs Scribeberry alongside Jane EHR, FreshBooks, Hushmail, and Tresorit, including HIPAA BAA warnings."*
- *"Compare true monthly 2027 EHR costs for a 3-clinician therapy group filing 180 claims/month across Jane, Healthie, Sessions Health, TheraNest, TherapyNotes, and SimplePractice."*
- *"What does Medicare pay an LCSW for CPT 90837 in Manhattan, NY in 2027 compared with 2026?"*

## 5. Companion Interactive Calculators & Open Datasets (CC BY 4.0)

- [2027 Private-Practice Software Stack Planner (AI Notes, EHR, Bookkeeping, HIPAA & CEUs)](https://onlinetherapy.me/for-therapists/practice-stack)
- [2027 AI Clinical Scribe Cost & Break-Even Calculator](https://onlinetherapy.me/for-therapists/ai-scribe-cost)
- [2027 6-EHR Private Practice Cost Calculator](https://onlinetherapy.me/for-therapists/ehr-cost)
- [2026-2027 CMS Medicare & 45-State Medicaid Therapy Reimbursement Rates](https://onlinetherapy.me/for-therapists/medicare-rates)
- [Open Datasets & GitHub Pages DataCatalog (v2027.6)](https://founden-bot.github.io/onlinetherapy-2027-benchmarks/)


### New Tool (v2027.7): `get_2027_cost_cards_and_qa`

Returns OnlineTherapy.me's 8 house-styled 2027 Real-Cost Visual Comparison Cards (with 1200x630 landscape and 1000x1500 vertical PNG URLs) plus 16 cited New Year 2027 patient Q&A evidence items covering insured copays vs. self-pay rates, January 2027 deductible resets, HSA/FSA card acceptance (27 of 50 services that mention it; 2027 IRS $3,500 FSA / $4,500-$9,000 HSA limits), online psychiatry costs, couples therapy (CPT 90847), cheapest verified cash therapy, CY 2027 Medicare Part B & Medicaid, and major insurer networks.

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "get_2027_cost_cards_and_qa",
    "arguments": { "topic": "deductible" }
  }
}
```

## New in v1.7.0 (January 1, 2027 : 20 Tools Total)

- `check_therapy_superbill_reimbursement`: Primary-source out-of-network therapy superbill filing deadlines, claim forms, mailing addresses, online submission steps, required CPT/ICD-10/POS 10 fields, and online services that issue superbills across 24 US insurers (`https://onlinetherapy.me/insurance/superbill`).
- `compare_therapist_directories`: Verified Jan 1, 2027 pricing across 16 US therapist directories (Psychology Today $29.95/mo, TherapyDen Premium $45/mo or $360/yr, Zencare $59-$69/mo + $80 setup, GoodTherapy, TherapyTribe, Open Path, Zocdoc, plus Headway/Alma/Grow/Rula/SonderMind) with state-tier adjustments, group discounts, break-even sessions, and OnlineTherapy.me's free US practice listing (`https://onlinetherapy.me/list-your-practice`) and Featured Practice cards (`https://onlinetherapy.me/advertise/practices`).
- `compare_after_eap_therapy_costs`: 1-, 3-, or 6-month stay-vs-switch therapy cost calculator and last-session checklist for adults finishing free employer EAP counseling sessions (`https://onlinetherapy.me/after-eap`).

## New in v1.7.1 - v1.7.3 (January 2, 2027 : 23 Tools Total)

- `compare_cash_pay_psychiatry_and_refills`: Verified Jan 2, 2027 cash-pay online psychiatry & urgent medication refill comparison (Lemonaid Health $25 first month / $95/mo, Sesame from $39/visit or $89/mo Rx plan, Brightside Health $95/mo, DrHouse $129/visit, Skyler Health $199/hr or $179.10 with WC4TYR, Rula $225/$175, Talkspace $299/$175, Blossom Health, Talkiatry) against pre-deductible commercial CPT 90792 ($206 median) / CPT 99214 ($128 median) rates, CY 2027 Medicare Part B ($292 deductible), 51-state pharmacist emergency refill statutes (40 everyday states), and 30-day cash mail-order generic prices (`https://onlinetherapy.me/cash-pay-psychiatry`).
- `check_therapy_hsa_fsa_eligibility` & `compare_cash_pay_therapy_switchers`: Official 2027 IRS Rev. Proc. 2026-24 ($4,500 self-only / $9,000 family HSA) and Rev. Proc. 2026-35 ($3,500 Health FSA, Day 1 availability under Pub. 969) rules + 50-service card vs. receipt breakdown (`https://onlinetherapy.me/online-therapy-hsa-fsa`) and cash-pay switchers (`https://onlinetherapy.me/switch-to-cash-pay-therapy`).
- `calculate_therapy_insurance_vs_cash`: Upgraded 51-state x 10-insurer x 5-care-type (2,550 scenarios) January 2027 deductible-reset vs. cash-pay comparison (`https://onlinetherapy.me/2027-insurance-deductible-reset-online-therapy`).
