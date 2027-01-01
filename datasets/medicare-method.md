# How to check the Medicare locality fees

January 1, 2027 · OnlineTherapy.me · CC BY 4.0

This release covers 2026 and 2027. Use it for research and planning. Check provider eligibility, modifiers and the date of service separately before billing. All amounts are allowed fees in US dollars, before patient cost sharing, sequestration or other claim adjustments.

## Reproduce the results

1. Download the [CSV](medicare-psychotherapy-rates-2026-2027.csv), [file manifest](locality-release.json) and [verification script](verify-medicare-localities.py) into the same folder.
2. Download the standard payment archives from the [CMS national payment files](https://www.cms.gov/medicare/payment/fee-schedules/physician/national-payment-amount-file). Use the four 2026 releases and the [December 17 reissue of PFREV27A](https://www.cms.gov/medicare/payment/fee-schedules/physician/national-payment-amount-file/pfrev27a). Name them as shown below. The 2026 quarterly supplements contain changes only.
3. From that folder run `python3 verify-medicare-localities.py .` using Python 3.10 or later. This requires only the standard library. Check the printed SHA-256 fingerprints against this record. A different source file could represent a later CMS correction.

For each year, locality and code, select the unmodified non-QP payment row. Locality IDs join the five-digit contractor number and the two-digit locality with a hyphen. Keep leading zeros. Read the non-facility and facility amounts from fields 6 and 7. The file uses the already rounded non-facility amount times 0.85 or 0.75, rounded half up to cents. A percentage illustrates an amount only where a clinician may bill that service.

The national examples in the manifest come from CMS relative values before geographic adjustment. The locality calculation multiplies each of work, practice expense and malpractice relative values by its own geographic index, adds those three products, then multiplies by the standard conversion factor. Round to cents. The check independently compares this result to the published payments.

The [Health Care Extenders and Improvement Act](https://www.govinfo.gov/content/pkg/BILLS-119hr2290enr/pdf/BILLS-119hr2290enr.pdf), sections 201 and 205, keeps the work index floor and the payment increase through December 31, 2027. The November projection and the temporary spring reduction are superseded.

```text
PFREV26a.zip 1199 matching rows ce670f78702767644a7d1a5888b6fd3fd9ab8ea9947c2c8192841b0091cec867
PFREV26b.zip 0 matching rows 5366677e02e7050d8520f4d3045e4f14682de1718b9fd4647a7d70098298b647
PFREV26c.zip 0 matching rows be1222dcf3967fcd22846cd2e043ec91f00c5b089bbc0f4ca9a693072b5fefbf
PFREV26d.zip 0 matching rows 4a6130bcceb35932cb5fb22966108c5b844fa5e87de8b1c5a9e7b3cb5cdfb85f
PFREV27a.zip 1199 matching rows bbfacdfd98b873f01f62d33c26506bb54f1350db9b8164ebb8a9a680d7afebdc
9592 amounts verified 20b16b2c940c484d4d0bff449ebf17bf171071536004f2c68317eb595614be7b
```

[Find the payment locality for a ZIP code](https://onlinetherapy.me/for-therapists/medicare-rates/zip-code?utm_source=github&utm_medium=dataset&utm_campaign=locality27). [Cite the January edition](https://doi.org/10.5281/zenodo.25859823).
