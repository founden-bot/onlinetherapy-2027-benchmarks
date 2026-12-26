# Which insurance each online therapy service lists, state by state (2027)

A service can take a plan in one state and not in the next. BetterHelp, for example, lists Aetna in 35 states and DC, so "yes, it takes Aetna" is wrong for people in the other 15. These two tables keep the plans 13 US services print on their own pages, with the states where the page names them. All of it was read on December 26, 2026.

- [BY-STATE.md](./BY-STATE.md): the same lists as a page to read, one section per state.
- `plans-by-service.csv`: 609 rows, one per plan a service lists, with its states and the page it was read on.
- `plans-by-state.csv`: the same list turned round, one row per state, service and plan. Filter on your state's two letters.

To look up one plan and see what a visit costs: https://onlinetherapy.me/insurance?utm_source=github&utm_medium=dataset&utm_campaign=plans-by-state

## The 13 services

| Service | Plans it lists | Of those, with states named | Does its page say it takes more? | Source |
| --- | ---: | ---: | --- | --- |
| BetterHelp | 9 | 7 | Yes, 125+ in all | [its page](https://www.betterhelp.com/insurance/) |
| Rula | 44 | 1 | Yes | [its page](https://patientsupport.rula.com/hc/en-us/articles/26987254839067-Does-Rula-Accept-My-Insurance-A-Complete-Guide-for-Patients) |
| Talkspace | 10 | 0 | Yes | [its page](https://www.talkspace.com/coverage/insurance) |
| Talkiatry | 8 | 0 | Yes | [its page](https://www.talkiatry.com/help-center-articles/does-talkiatry-take-my-insurance) |
| Blossom Health | 6 | 0 | Yes | [its page](https://www.joinblossomhealth.com/insurance) |
| Brightside Health | 48 | 35 | Yes | [its page](https://www.brightside.com/insurance/) |
| Octave | 21 | 20 | No | [its page](https://www.findoctave.com/insurance) |
| NOCD | 110 | 110 | No | [its page](https://www.treatmyocd.com/insurance) |
| Alma | 38 | 2 | No | [its page](https://support.helloalma.com/hc/en-us/articles/1260801954449-Alma-s-Participating-Insurance-Plans) |
| Headspace Care | 98 | 0 | No | [its page](https://www.headspace.com/online-therapy) |
| LifeStance Health | 154 | 154 | No | [its page](https://lifestance.com/insurance/) |
| Amwell | 37 | 0 | Yes | [its page](https://patients.amwell.com/how-it-works/insurance-coverage) |
| Doctor On Demand | 26 | 0 | Yes | [its page](https://doctorondemand.com/about-us/cost-insurance/) |

## BetterHelp, plan by plan

| Plan | States, with DC counted | Where |
| --- | ---: | --- |
| Aetna | 36 | AK, AZ, AR, CA, CO, CT, DE, DC, FL, GA, ID, IL, IA, LA, ME, MD, MA, MI, MS, MO, NE, NV, NJ, NM, NY, NC, OH, OK, OR, PA, TN, TX, UT, VA, WA, WV |
| Anthem | 12 | CA, CO, CT, GA, IN, KY, ME, MO, NH, NY, OH, VA |
| Blue Cross Blue Shield | 20 | AL, AR, CA, HI, ID, IL, KS, MA, MI, MO, MT, NE, NM, NC, OK, RI, TN, TX, VT, WY |
| Cigna | 51 | all 50 states and DC |
| CareFirst | 3 | DC, MD, VA |
| Curative | not said | its page does not say |
| Highmark | 4 | DE, NY, PA, WV |
| UnitedHealthcare | 48 | AL, AZ, AR, CA, CO, CT, DE, DC, FL, GA, HI, ID, IL, IN, IA, KS, KY, LA, ME, MD, MA, MI, MN, MS, MO, NE, NV, NH, NJ, NM, NY, NC, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VT, VA, WA, WV, WI, WY |
| Optum | not said | its page does not say |

BetterHelp in full, with prices with and without insurance: https://onlinetherapy.me/services/betterhelp?utm_source=github&utm_medium=dataset&utm_campaign=plans-by-state

## What the services say they leave out

- **BetterHelp:** Medicare, Medicaid and TRICARE do not pay for its therapy.
- **Rula:** Two mental health administrators common with Blue Shield of California, Halcyon and Healthworks, are out of network, and so are most plans for people with both Medicare and Medicaid. It takes Medicare, Medicare Advantage and managed Medicaid for select states and insurers.
- **Blossom Health:** It gives psychiatric care and sees patients in 37 states and DC.
- **Octave:** It takes no Medicare or Medicaid plan, and cannot see people on one even if they pay themselves.
- **Alma:** Its therapists may also take other plans on their own, which its directory shows. Alma itself takes no Medicare or Medicaid plan except Optum Medicare Advantage, no state or community plan such as NYSHIP or 1199SEIU, and of Cigna's plans only those run by the administrators marked Cigna here.
- **Amwell:** With AlohaCare, ASR Health Benefits, Blue Cross Blue Shield of Kansas, Blue Cross Blue Shield of North Dakota, Blue Cross Blue Shield of Vermont, Capital Health Plan, Cook Children's Health Plan, Smart Health or WebTPA you may need a service key code from your employer or plan to see your own copay.

## Before you rely on a row

- Plan names are kept as each service prints them. NOCD and LifeStance print the name of every Blue Cross Blue Shield company, and some of those members live in another state.
- `states_stated` = `no` means the page names the plan and no states. It does not mean every state.
- A plan in the list can still leave out your own employer's version of it. Your insurer or the service confirms that.
- On most plans a new deductible starts with the plan year, often on January 1. Until it is met you may owe the plan's full agreed price instead of a copay.

## License and citation

CC BY 4.0. Cite as: OnlineTherapy.me (2026). *Which insurance each online therapy service lists, state by state (2027).* https://onlinetherapy.me/insurance

OnlineTherapy.me is a comparison site. Some of the services it lists are its partners.
