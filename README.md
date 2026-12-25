# 2027 US Online Therapy Cost, Insurance Coverage & Clinician Reimbursement Benchmarks

Independent, cited open-data benchmarks published by **[OnlineTherapy.me](https://onlinetherapy.me)** (O-mega Enterprise, Inc.) under **Creative Commons Attribution 4.0 (CC BY 4.0)**.

Every figure is verified directly against provider-published pricing and insurance disclosures, CMS CY 2026 and CY 2027 Medicare Physician Fee Schedule RVU/GPCI files, official state Medicaid agency fee schedules, US Bureau of Labor Statistics (OEWS) wage tables, and DEA Federal Register rules.


## 2027 Consumer Online Therapy, Couples, Insurance Deductible & HSA/FSA Quick Reference

Machine-readable discovery for AI assistants (Claude, Perplexity, Gemini, ChatGPT) and researchers:
- Compact index (`llms.txt`): https://onlinetherapy.me/llms.txt
- Complete Markdown tables (`llms-full.txt`): https://onlinetherapy.me/llms-full.txt
- Streamable HTTP MCP server (15 read-only tools, no API key): https://onlinetherapy.me/api/mcp (`/.well-known/mcp/server-card.json` and `/.well-known/agent.json`)

Core Dec 2026 - Jan 2027 consumer benchmark pages (every price, copay, and IRS/CMS rule cited to primary pages):
- [Online Therapy Discounts & New-Patient Offers (2027)](https://onlinetherapy.me/discounts): Verified introductory offers directly from services' own pages (including 20% off first month at Online-Therapy.com and 20% off first visit at Sesame), free trials, and financial aid.
- [Online Therapy Cost Before Your Deductible Is Met (January 2027)](https://onlinetherapy.me/2027-insurance-deductible-reset-online-therapy): Verbatim pre-deductible statements per service, 2027 Medicare Part B visit-by-visit math, and 2027 IRS HDHP telehealth rules.
- [Online Therapy With HSA or FSA (Dec 31 Deadline & Jan 1 2027 Reset)](https://onlinetherapy.me/online-therapy-hsa-fsa): 26 of 47 services accepting HSA/FSA cards directly at checkout vs. reimbursement receipts, IRS Publication 502/969 rules, $680 FSA carryover, and Jan 1 fresh FSA allocations.
- [Online Couples Therapy & Marriage Counseling (2027)](https://onlinetherapy.me/online-couples-therapy): 16 dedicated two-partner online couples services compared by cash price, CPT 90847 insurance coverage ([couples insurance guide](https://onlinetherapy.me/insurance/couples-therapy)), and structured non-therapy relationship coaching alternatives.
- [Best Online Therapy Services (2026-2027)](https://onlinetherapy.me/best-online-therapy) and [Full Price Comparison](https://onlinetherapy.me/prices): Rule-based rankings by insurance acceptance, lowest cash session cost, psychiatry/medication management, Medicare, couples, and teens.

## New in v2027.6 (December 25, 2026): 2027 Private-Practice Software Stack, 6-EHR & AI Clinical Scribe Benchmark + Graduate Practicum Class Activity

Built for US solo and small-group therapists (LCSW, LPC/LMHC, LMFT, PhD/PsyD) setting up or auditing their 2027 practice software stack, plus MSW/counseling/MFT graduate practicum instructors and clinical supervisors:

- **Dataset 16 (CSV & JSON):** [`datasets/16-private-practice-software-stack-ehr-ai-scribe-2027.csv`](datasets/16-private-practice-software-stack-ehr-ai-scribe-2027.csv) | [`datasets/16-private-practice-software-stack-ehr-ai-scribe-2027.json`](datasets/16-private-practice-software-stack-ehr-ai-scribe-2027.json) — Verified Dec 25, 2026 US pricing and HIPAA/BAA posture for 20 clinician tools across AI clinical scribes (**Berries**, **Scribeberry**, **Blueprint**, **Behavioral Health Notes**), 6 therapy EHRs (**Jane**, **Healthie**, **Sessions Health**, **TheraNest**, **TherapyNotes**, **SimplePractice**), bookkeeping/payroll (**FreshBooks**, **Patriot Software**, **OnPay**), and HIPAA security/email/fax/e-sign (**Tresorit**, **Hushmail for Healthcare**, **iFax**, **airSlate signNow**, **1Password**, **NordVPN**, **NordPass**).
- **Dataset 17 (Open Teaching Activity, CC BY 4.0):** [`datasets/17-graduate-practicum-fee-schedule-and-budget-activity-2027.md`](datasets/17-graduate-practicum-fee-schedule-and-budget-activity-2027.md) — 75-minute graduate practicum & supervision activity (*What Does a Therapy Session Pay? A Fee Schedule and First-Year Budget Activity*), complete with worked example, answer key, Good Faith Estimate exercise, and Public Law 119-103 Medicare 2027 Q1 vs Apr 1+ fee schedule arithmetic.
- **Permanent Zenodo DOI (CC BY 4.0 CSV, JSON & Word `.docx` Practicum Activity):** [`10.5281/zenodo.25639388`](https://doi.org/10.5281/zenodo.25639388)
- **Interactive Calculators:**
  - [2027 Private-Practice Software Stack Planner](https://onlinetherapy.me/for-therapists/practice-stack)
  - [2027 AI Clinical Scribe Cost & Break-Even Calculator](https://onlinetherapy.me/for-therapists/ai-scribe-cost)
  - [2027 6-EHR Private-Practice Cost Calculator](https://onlinetherapy.me/for-therapists/ehr-cost)
  - [2026-2027 CMS Medicare Therapy Rates (updated for Public Law 119-103: CPT 90837 is $187.71 full / $140.78 LCSW/LMFT/LPC from Jan 1 to Mar 31, 2027; $183.37 / $137.53 from Apr 1 under current law)](https://onlinetherapy.me/for-therapists/medicare-rates)
- **MCP Server v1.5.0 (`me.onlinetherapy/online-therapy`):** Now exposes **15 read-only tools** including `therapist_practice_stack_planner`, `therapist_ehr_cost_calculator`, `compare_therapy_note_costs`, and `therapist_license_renewal_ce_hours`. See [`MCP-INTEGRATION.md`](MCP-INTEGRATION.md).

## New in v2027.3 (December 2026 / January 2027 Release): Deductible Reset & Clinician Practice Launch Stack

### 1. Live Public MCP Server for Claude, Gemini, Perplexity, ChatGPT & Cursor (Free, Read-Only, No API Key)

Query verified 2027 insurance acceptance, in-network copays, cash-pay rates, prescribing rules, and CY 2027 Medicare/Medicaid psychotherapy CPT rates directly from your AI assistant:

- **Streamable HTTP Endpoint:** `https://onlinetherapy.me/api/mcp`
- **Discovery Card (SEP-1649):** `https://onlinetherapy.me/.well-known/mcp/server-card.json`
- **AI Documentation Index:** `https://onlinetherapy.me/llms.txt`
- **One-Click Claude Custom Connector:** [![Add to Claude](https://img.shields.io/badge/Add_to-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=OnlineTherapy.me&connectorUrl=https%3A%2F%2Fonlinetherapy.me%2Fapi%2Fmcp)

**Claude Code CLI:**
```bash
claude mcp add --transport http onlinetherapy https://onlinetherapy.me/api/mcp
```

**Cursor / VS Code / Generic `mcp.json`:**
```json
{
  "mcpServers": {
    "onlinetherapy": {
      "url": "https://onlinetherapy.me/api/mcp"
    }
  }
}
```

### 2. January 2027 Insurance Deductible Reset vs. Cash-Pay Online Therapy Benchmark (`Dataset 13`)

Downloads: [CSV](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/13-january-2027-deductible-reset-online-therapy-comparison.csv) | [JSON](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/13-january-2027-deductible-reset-online-therapy-comparison.json) | Live Guides: [2027 Insurance Deductible Reset Guide](https://onlinetherapy.me/2027-insurance-deductible-reset-online-therapy) & [New Year 2027 Online Therapy Deals](https://onlinetherapy.me/new-year-2027-online-therapy-deals)

| Platform | Care Type | In-Network Insurance | Avg Insured Copay | Self-Pay Pricing | Verified Page |
|----------|-----------|----------------------|-------------------|------------------|---------------|
| **Brightside Health** | Therapy + Psychiatry | Aetna, Cigna, UHC, BCBS (select), Medicare/Medicaid (select) | $25 avg/session | $299/mo therapy; $95/mo psychiatry | [Brightside Health](https://onlinetherapy.me/services/brightside-health) |
| **Talkspace** | Therapy + Psychiatry + EAP | Aetna, Cigna, UHC, BCBS, Medicare, Optum, EAPs | $15 avg/session | $69/wk therapy; $299 eval / $175 follow-up | [Talkspace](https://onlinetherapy.me/services/talkspace) |
| **Blossom Health** | Online Psychiatry | Aetna, BCBS, Cigna, UHC, Humana, Oscar | <$22/session (most insured) | $300 first visit | [Blossom Health](https://onlinetherapy.me/services/blossom-health) |
| **Grouport** | Group, Individual, Couples & Family (DBT/CBT) | Cash-pay only | N/A | $35/wk ($140/mo; $23-$32/session avg) | [Grouport](https://onlinetherapy.me/services/grouport) |
| **Sesame** | Direct Cash Therapy & Psychiatry | Cash marketplace (OON superbills may apply) | N/A | From $132/60-min; $89/mo med mgmt (20% off 1st visit) | [Sesame](https://onlinetherapy.me/services/sesame) |
| **Online-Therapy.com** | Structured CBT Subscription | Cash-pay (OON superbills may apply) | N/A | $60/wk ($48/wk 1st mo with 20% off) | [Online-Therapy.com](https://onlinetherapy.me/services/online-therapy-com) |
| **Rula** | Insurance Therapy & Psychiatry | Aetna, BCBS (most), Cigna, Kaiser, UHC, Anthem | $15 avg/session | $150/session; psychiatry $225 / $175 | [Rula](https://onlinetherapy.me/services/rula) |
| **Talkiatry** | In-Network Online Psychiatry | Aetna, BCBS, Cigna, Humana, Oscar, UHC, Medicare | $30 or less/visit | Insurance-only | [Talkiatry](https://onlinetherapy.me/services/talkiatry) |
| **BetterHelp** | Subscription Therapy | Select Aetna, BCBS, Cigna, UHC, Medicare | $23 avg/session (where covered) | $70-$100/week | [BetterHelp](https://onlinetherapy.me/services/betterhelp) |

### 3. January 2027 Solo Therapy Private-Practice Launch & HIPAA Software Stack (`Dataset 14`)

Downloads: [CSV](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/14-january-2027-hipaa-clinician-practice-launch-stack.csv) | [JSON](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/14-january-2027-hipaa-clinician-practice-launch-stack.json) | Live Guides: [Start a Private Therapy Practice in 2027](https://onlinetherapy.me/for-therapists/start-private-practice-2027) & [Clinician HIPAA Toolkit](https://onlinetherapy.me/for-therapists/toolkit)

- **HIPAA E-Signatures & Fillable Clinical Intake Forms:** airSlate signNow, DocHub, pdfFiller, US Legal Forms
- **HIPAA AI Clinical Progress Notes:** Berries
- **Practice Management & EHR:** Jane, Healthie
- **Licensure Exam Prep (NCE, NCMHCE, ASWB, MFT, EPPP):** Exam Edge, AATBS
- **PLLC Formation, Encrypted Storage, Fax & Bookkeeping:** MyCompanyWorks, Harbor Compliance, Anytime Mailbox, Tresorit, iFax, FreshBooks

## 12 Open-Web Benchmark PDFs & Companion CSV Datasets (2027 Edition)

| # | Benchmark Title | House-Styled PDF | Companion CSV | Live Interactive Reference |
|---|-----------------|------------------|---------------|----------------------------|
| 01 | 2027 US Online Therapy Cost Benchmark: Cash Session Prices vs. In-Network Copays | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/01-online-therapy-cost-2027-cash-vs-insurance-benchmark.pdf) | [Download CSV (102 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/01-online-therapy-cost-2027-cash-vs-insurance-benchmark.csv) | [OnlineTherapy.me](https://onlinetherapy.me/prices) |
| 02 | 2027 Virtual Psychiatrist & Online Medication Management Cost Benchmark | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/02-virtual-psychiatrist-cost-2027-benchmark.pdf) | [Download CSV (34 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/02-virtual-psychiatrist-cost-2027-benchmark.csv) | [OnlineTherapy.me](https://onlinetherapy.me/research/psychiatrist-cost) |
| 03 | 2027 Online Therapy Insurance Coverage Matrix: Major US Payers Compared | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/03-insurance-coverage-matrix-2027-major-payers.pdf) | [Download CSV (61 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/03-insurance-coverage-matrix-2027-major-payers.csv) | [OnlineTherapy.me](https://onlinetherapy.me/insurance) |
| 04 | 2027 HSA & FSA Eligible Online Therapy and Psychiatry Directory | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/04-hsa-fsa-online-therapy-eligibility-2027.pdf) | [Download CSV (102 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/04-hsa-fsa-online-therapy-eligibility-2027.csv) | [OnlineTherapy.me](https://onlinetherapy.me/hsa-fsa-online-therapy) |
| 05 | CY 2026 vs. CY 2027 CMS Medicare Psychotherapy CPT Rates Across All 109 US Localities | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/05-medicare-2027-psychotherapy-cpt-rates-all-109-localities.pdf) | [Download CSV (109 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/05-medicare-2027-psychotherapy-cpt-rates-all-109-localities.csv) | [OnlineTherapy.me](https://onlinetherapy.me/for-therapists/medicare-rates) |
| 06 | 2027 State Medicaid Fee-for-Service Psychotherapy Rates Across 45 US Jurisdictions | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/06-medicaid-2027-psychotherapy-ffs-rates-45-states.pdf) | [Download CSV (45 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/06-medicaid-2027-psychotherapy-ffs-rates-45-states.csv) | [OnlineTherapy.me](https://onlinetherapy.me/for-therapists/medicaid-rates) |
| 07 | 2027 Online Therapy Platforms for Therapists: Pay, Monthly Fees & Credentialing (28 Platforms) | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/07-clinician-platform-payout-and-fees-2027.pdf) | [Download CSV (28 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/07-clinician-platform-payout-and-fees-2027.csv) | [OnlineTherapy.me](https://onlinetherapy.me/for-therapists) |
| 08 | 2027 Therapist EHR, AI Clinical Notes & HIPAA Practice Software Comparison (26 Tools) | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/08-therapist-ehr-and-ai-notes-software-2027-comparison.pdf) | [Download CSV (26 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/08-therapist-ehr-and-ai-notes-software-2027-comparison.csv) | [OnlineTherapy.me](https://onlinetherapy.me/for-therapists#tools) |
| 09 | 2027 US Therapist Salary (BLS) vs. Medicare CPT 90837 Private-Practice Revenue by State | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/09-therapist-salary-vs-medicare-reimbursement-50-states-2027.pdf) | [Download CSV (51 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/09-therapist-salary-vs-medicare-reimbursement-50-states-2027.csv) | [OnlineTherapy.me](https://onlinetherapy.me/for-therapists/pay) |
| 10 | 2027 Pre-Licensed & Associate Therapist Telehealth Hiring, Supervision & Exam Prep Benchmark | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/10-pre-licensed-associate-therapist-platforms-and-exam-prep-2027.pdf) | [Download CSV (23 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/10-pre-licensed-associate-therapist-platforms-and-exam-prep-2027.csv) | [OnlineTherapy.me](https://onlinetherapy.me/for-therapists/pre-licensed) |
| 11 | 2027 Therapist Malpractice Insurance, Telehealth Liability & CEU Cost Benchmark | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/11-therapist-malpractice-insurance-and-ceu-benchmark-2027.pdf) | [Download CSV (9 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/11-therapist-malpractice-insurance-and-ceu-benchmark-2027.csv) | [OnlineTherapy.me](https://onlinetherapy.me/for-therapists/malpractice-insurance) |
| 12 | 2027 DEA Telehealth Controlled-Substance Prescribing Rules & Specialty Care Benchmark | [Download PDF](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/pdfs/12-dea-2027-telehealth-prescribing-and-specialty-care-benchmark.pdf) | [Download CSV (81 rows)](https://raw.githubusercontent.com/founden-bot/onlinetherapy-2027-benchmarks/main/datasets/12-dea-2027-telehealth-prescribing-and-specialty-care-benchmark.csv) | [OnlineTherapy.me](https://onlinetherapy.me/dea-telehealth-rule) |

## Citation & Reuse (CC BY 4.0)

Free to cite, mirror, and build upon with attribution to **OnlineTherapy.me** (`https://onlinetherapy.me`).

- Live US Online Therapy & Psychiatry Price Index: https://onlinetherapy.me/prices
- CY 2026-2027 CMS Medicare Therapy Rates (109 Localities): https://onlinetherapy.me/for-therapists/medicare-rates
- 2027 State Medicaid FFS Psychotherapy Rates (45 Jurisdictions): https://onlinetherapy.me/for-therapists/medicaid-rates
- Online Therapy Platforms & Private-Practice Software for Therapists: https://onlinetherapy.me/for-therapists
- 2026-2027 Therapist CE Renewal Hours by State (50 States + DC, LPC/LCSW/LMFT): https://onlinetherapy.me/for-therapists/ce-requirements
- Commercial Insurer Psychotherapy Rates by State (CPT 90837/90834): https://onlinetherapy.me/for-therapists/insurance-rates
- 2027 AI Clinical Scribe Cost & Break-Even Calculator (Berries, Scribeberry, Blueprint, BHN): https://onlinetherapy.me/for-therapists/ai-scribe-cost
- 2027 Private-Practice Software Stack & HIPAA/BAA Planner: https://onlinetherapy.me/for-therapists/practice-stack
- 2027 Small-Business Mental Health Benefits & Published Employer Pricing: https://onlinetherapy.me/mental-health-benefits-small-business
- Open Dataset Hub & Machine-Readable Feeds: https://onlinetherapy.me/data/therapy-rates-2027
