# 2027 US Out-of-Network Therapy Superbill Filing Deadlines & Claim Forms

Primary-source out-of-network therapy superbill filing deadlines, claim forms, submission methods, and required fields across **24 US health insurers** (verified 2026-12-27).

- **Interactive superbill guide & insurer pages:** https://onlinetherapy.me/insurance/superbill
- **Free fillable superbill template (PDF, Word, Excel):** https://onlinetherapy.me/for-therapists/superbill-template
- **January 2027 deductible reset guide:** https://onlinetherapy.me/2027-insurance-deductible-reset-online-therapy
- **Live keyless MCP tool (`check_therapy_superbill_reimbursement`):** `POST https://onlinetherapy.me/api/mcp`
- **License:** CC BY 4.0 (attribution: OnlineTherapy.me)

## Filing Deadlines by Insurer

| Insurer | Filing Deadline | How to Submit | Plan Scope | Detailed Claim Form & Address |
| --- | --- | --- | --- | --- |
| Anthem Blue Cross | 90 or 180 days, by state | online or by mail | Plans you buy yourself. 90 days: GA, IN, KY, ME, MO, OH, WI. 180 days: CA, NH, VA. | [Guide](https://onlinetherapy.me/insurance/superbill/anthem) |
| Cigna | 180 days | online or by mail | Unless your plan or your state gives you longer. | [Guide](https://onlinetherapy.me/insurance/superbill/cigna) |
| UnitedHealthcare | 1 year in most states | online or by mail | Plans you buy yourself. 15 months: CO, LA, NJ. 2 years: MD. | [Guide](https://onlinetherapy.me/insurance/superbill/unitedhealthcare) |
| Blue Shield of California | 1 year | by mail | Plans you buy yourself. | [Guide](https://onlinetherapy.me/insurance/superbill/blue-shield-of-california) |
| CHAMPVA | 1 year | Online on va.gov, or by mail with VA Form 10-7959A | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill) |
| TRICARE | 1 year | by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/tricare) |
| Florida Blue | 1 year | by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/florida-blue) |
| Premera Blue Cross | 365 days | online or by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/premera) |
| Horizon Blue Cross Blue Shield of New Jersey | 12 months | online or by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/horizon) |
| Independence Blue Cross | 12 months | online or by mail | PPO plans, with a written notice within 20 days. HMO members ask for the form first. | [Guide](https://onlinetherapy.me/insurance/superbill/independence-blue-cross) |
| CareFirst BlueCross BlueShield | 1 year in Virginia | online or by mail | Maryland and DC: in your plan document. | [Guide](https://onlinetherapy.me/insurance/superbill/carefirst) |
| FEP Blue, for federal employees | December 31 of the next year | online or by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/fep-blue) |
| G.E.H.A, for federal employees | December 31 of the next year | online, by mail or by fax | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/geha) |
| Blue Cross and Blue Shield of Texas | December 31 of the next year | online or by mail | HealthSelect, the plan of Texas state employees: 18 months. | [Guide](https://onlinetherapy.me/insurance/superbill/bcbs-texas) |
| Blue Cross and Blue Shield of Illinois | December 31 of the next year | online or by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/bcbs-illinois) |
| Highmark Blue Cross Blue Shield | 15 months | by mail | Its rules for central and southeastern Pennsylvania and northeastern New York. | [Guide](https://onlinetherapy.me/insurance/superbill/highmark) |
| Aetna | In your plan document | by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/aetna) |
| Kaiser Permanente | In your plan document | online or by mail | Only plans that pay outside Kaiser, such as its PPO and point-of-service plans. | [Guide](https://onlinetherapy.me/insurance/superbill/kaiser) |
| UMR | In your plan document | online, by mail or by fax | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/umr) |
| Humana | In your plan document | by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/humana) |
| Oxford Health Plans | In your plan document | by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/oxford) |
| Meritain Health | In your plan document | online, by mail or by fax | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/meritain) |
| Blue Cross Blue Shield of Michigan | In your plan document | online or by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/bcbs-michigan) |
| Blue Cross Blue Shield of Massachusetts | In your plan document | by mail | Check plan document | [Guide](https://onlinetherapy.me/insurance/superbill/bcbs-massachusetts) |

## Required Fields on a Therapy Superbill

- **Your name:** Exactly as on your insurance card, with your date of birth and member number.
- **Your therapist:** Name, address, license, tax number and NPI, the ten-digit number every therapist has.
- **Each date:** One line for each session, never one total for the month.
- **A diagnosis code:** The condition you are treated for. F41.1 is generalized anxiety.
- **A session code:** 90834 is about 45 minutes, 90837 about an hour, 90791 the first visit.
- **A place code:** 10 means that you were at home, on video.
- **The price:** What each session cost, and that you paid it.

## Key Federal & Plan Rules

- **Claim decision timeline (ERISA / DOL):** Post-service health claims must be decided within a reasonable time period, and no later than 30 days after the plan receives the claim.
- **Appeal window:** you have at least 180 days to file an appeal
- **HMO plans:** It generally won't cover out-of-network care except in an emergency.
- **EPO plans:** A managed care plan where services are covered only if you use doctors, specialists, or hospitals in the plan’s network (except in an emergency).
- **Medicare opt-out providers:** Medicare won’t pay for items or services you get from provider that opts out, except in emergencies.

## Files Included

- `superbill-insurer-deadlines-2027.csv`: Structured table of all 24 insurers, deadlines, claim form names, mailing addresses, and canonical guide URLs.
- `superbill-insurer-deadlines-2027.json`: Complete JSON payload including required superbill fields and federal rules.
