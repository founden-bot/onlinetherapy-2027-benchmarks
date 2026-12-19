# OnlineTherapy.me Public MCP Server Integration Guide (Claude, Gemini, Perplexity, Cursor, ChatGPT)

**Endpoint:** `https://onlinetherapy.me/api/mcp` (Streamable HTTP, read-only, no API key required)  
**Official MCP Registry:** `me.onlinetherapy/online-therapy` (`v1.3.0`)  
**Discovery Card (SEP-1649):** `https://onlinetherapy.me/.well-known/mcp/server-card.json`  
**AI Index:** `https://onlinetherapy.me/llms.txt`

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

## 3. All 11 Verified Read-Only Tools

| Tool | What It Queries |
|---|---|
| `search_online_therapy_services` | Filter 104 US therapy & psychiatry services by insurance plan, self-pay price, prescribing, age group, or specialty |
| `get_online_therapy_service` | Complete sourced pricing, insurance plans, prescribing rules, and states for one platform (e.g., Brightside Health, Talkspace, Blossom Health, Grouport, Sesame, Online-Therapy.com, Rula, Talkiatry) |
| `compare_online_therapy_services` | Side-by-side comparison of 2 to 4 platforms |
| `check_online_therapy_insurance_coverage` | Plan-by-plan acceptance for Aetna, BCBS, Cigna, UnitedHealthcare, Humana, Kaiser, Oscar, TRICARE, Medicare, Medicaid |
| `best_online_therapy_by_need` | Rule-based rankings by clinical need or budget |
| `online_therapy_prices_overview` | Per-session price census across US telehealth therapy |
| `online_therapy_discounts_and_promo_codes` | Provider-published new-patient offers and discounts |
| `therapist_platforms_pay_and_fees` | Clinician pay rates, fees, and credentialing across telehealth platforms |
| `lookup_therapy_cpt_rate` | CY 2026-2027 CMS Medicare (109 localities) & 45-state Medicaid CPT 90837/90834/90792 reimbursement |
| `match_therapy_cost_and_coverage` | Match 2027 options by US state, insurance/Medicaid/self-pay, and care type |
| `calculate_therapy_insurance_vs_cash` | 6-month January deductible-reset cost math (in-network vs fixed cash-pay) |

## 4. High-Intent January 2027 Prompts

- *"Compare January 2027 in-network online therapy copays (Brightside Health, Talkspace, Rula, Blossom Health) vs cash-pay options (Grouport, Sesame, Online-Therapy.com) before my $3,000 deductible is met."*
- *"Look up CY 2027 Medicare CPT 90837 reimbursement for Manhattan, NY and Los Angeles, CA."*
- *"Which US online psychiatry platforms take Aetna and prescribe anxiety medication?"*

## 5. Companion Web Guides & Open Datasets (CC BY 4.0)

- [2027 Insurance Deductible Reset & Online Therapy Costs](https://onlinetherapy.me/2027-insurance-deductible-reset-online-therapy)
- [Start a Private Therapy Practice in 2027 (PLLC, Credentialing & HIPAA Stack)](https://onlinetherapy.me/for-therapists/start-private-practice-2027)
- [Clinician HIPAA Software Toolkit (signNow, DocHub, pdfFiller, US Legal Forms, Berries, Exam Edge)](https://onlinetherapy.me/for-therapists/toolkit)
- [30 Open Datasets & GitHub Pages DataCatalog (v2027.3)](https://founden-bot.github.io/onlinetherapy-2027-benchmarks/)
