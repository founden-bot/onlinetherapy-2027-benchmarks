# Free 2027 Therapy Cost & Deductible Calculator Embed Kit (CC BY 4.0)

Embed OnlineTherapy.me's interactive 51-state **2027 Therapy Deductible Reset vs. Self-Pay Calculator** on any HR benefits guide, college student wellness page, employee resource intranet, or self-improvement blog.

- **License:** CC BY 4.0 (free for commercial and non-commercial use with attribution to OnlineTherapy.me)
- **Privacy:** Zero cookies, zero third-party ad trackers, zero external scripts
- **Responsive:** Works cleanly from 300px mobile cards up to full-width desktop columns
- **Interactive Calculator:** https://founden-bot.github.io/onlinetherapy-2027-benchmarks/calculator.html
- **Full 2027 Guide & Return-Buyer Shortlist:** https://onlinetherapy.me/2027-insurance-deductible-reset-online-therapy#cost-calculator

## 1. HR & People Ops (January HDHP / Open-Enrollment Benefits Portal)

Pre-configured for the IRS 2027 HDHP minimum individual deductible ($1,750) and weekly therapy (4x/month). Replace `state=CA` with any 2-letter US state code (`NY`, `TX`, `IL`, `WA`, etc.):

```html
<iframe
  src="https://founden-bot.github.io/onlinetherapy-2027-benchmarks/widget.html?state=CA&care=anxiety&ded=1750&copay=25&freq=4"
  title="2027 Online Therapy Deductible & Out-of-Pocket Cost Calculator (OnlineTherapy.me)"
  width="100%"
  height="680"
  style="border:1px solid #e2e8f0;border-radius:12px;"
  loading="lazy">
</iframe>
```

## 2. College & University Counseling / Student Wellness Portals

Pre-configured for lower student-plan deductibles ($500) and biweekly sessions (2x/month), helping students compare parent-plan coverage, campus referrals, and low-cost self-pay platforms:

```html
<iframe
  src="https://founden-bot.github.io/onlinetherapy-2027-benchmarks/widget.html?state=CA&care=anxiety&ded=500&copay=25&freq=2"
  title="2027 Student Therapy Cost & Insurance Calculator (OnlineTherapy.me)"
  width="100%"
  height="680"
  style="border:1px solid #e2e8f0;border-radius:12px;"
  loading="lazy">
</iframe>
```

## 3. Self-Improvement, Couples & Personal-Finance Guides

Pre-configured for couples counseling or psychiatry comparisons (`care=couples`, `care=psychiatry`, `care=adhd`, or `care=teen`):

```html
<iframe
  src="https://founden-bot.github.io/onlinetherapy-2027-benchmarks/widget.html?state=NY&care=couples&ded=1750&copay=25&freq=2"
  title="2027 Online Couples Therapy Cost Calculator (OnlineTherapy.me)"
  width="100%"
  height="680"
  style="border:1px solid #e2e8f0;border-radius:12px;"
  loading="lazy">
</iframe>
```

## Supported Query Parameters

| Parameter | Values | Default |
|---|---|---|
| `state` | Any US state code (`AL` through `WY`, `DC`) | `CA` |
| `care` | `anxiety`, `couples`, `teen`, `psychiatry`, `adhd` | `anxiety` |
| `ded` | Remaining 2027 deductible in USD (`0` to `10000`) | `1750` |
| `copay` | Post-deductible copay in USD (`0` to `250`) | `25` |
| `freq` | Visits per month (`1`, `2`, `4`) | `4` |

## Data Sources

The calculator uses the first insurer in each state with typical prices for the first visit and follow-ups. When a pair is unavailable, the example names the national median across insurer and state pairs. Individual and teen therapy use an intake and 45-minute visits. Psychiatry and ADHD use a psychiatric evaluation and medication follow-ups, excluding separate tests. The couples estimate applies only when family therapy is covered. Weekly plans use four weeks per month. Each visit is capped at its allowed amount, including the copay on any balance after reaching the deductible.

In `datasets/2027-calculator-data.json`, use `comparison.states[code][care]` for the two rates and their source. Its cash and insured arrays are indexes into `comparison.cashOptions` and `comparison.insuredOptions`. Only these state and care combinations describe eligibility. The original top-level fields remain available for older readers. The legacy state rate represents a 45-minute counseling visit. Medicare and Medicaid reference amounts do not enter the calculation. See https://onlinetherapy.me/data/therapy-pricing-insurance-2027.

## 4. US Spanish Edition (Terapia en línea en español, 51 estados)

Full Spanish-language calculator (`calculadora-es.html`) and zero-tracker iframe widget (`widget-es.html`) linking directly to OnlineTherapy.me's Spanish guides (`/es/deducible-seguro-terapia-enero-2027`, `/es/rula-en-espanol`, `/es/betterhelp-en-espanol`, `/es/talkspace-en-espanol`):

```html
<iframe
  src="https://founden-bot.github.io/onlinetherapy-2027-benchmarks/widget-es.html?state=CA&care=anxiety&ded=1750&copay=25&freq=4"
  title="Calculadora de Deducible 2027 para Terapia en Línea (OnlineTherapy.me)"
  width="100%"
  height="680"
  style="border:1px solid #e2e8f0;border-radius:12px;"
  loading="lazy">
</iframe>
```
