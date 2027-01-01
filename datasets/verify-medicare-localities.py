"""Reconcile the public sample with the standard (non-QP), unmodified CMS payment rows.

Run after export-medicare-localities.mts with the directory holding its output and
the official CMS PFREV26a.zip, PFREV26b.zip, PFREV26c.zip, PFREV26d.zip and
PFREV27a.zip. The 2027 archive must include the December 17 payment revision.
https://www.cms.gov/medicare/payment/fee-schedules/physician/national-payment-amount-file
"""
from csv import DictReader, reader
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import json
import sys
from zipfile import ZipFile


def cms_rows(archive, wanted):
    with ZipFile(archive) as outer:
        inner = next((name for name in outer.namelist() if name.endswith("nonQP.zip")), None)
        if inner:
            with ZipFile(BytesIO(outer.read(inner))) as payment:
                yield from standard(payment, wanted)
        else:
            yield from standard(outer, wanted)


def standard(payment, wanted):
    name, = (n for n in payment.namelist() if n.lower().endswith(".txt"))
    codes = {c.encode("ascii") for _, _, c in wanted}
    with payment.open(name) as lines:
        for line in lines:
            if not line.strip() or line.startswith(b'"TRL-'):
                continue
            fields = line.split(b'","', 4)
            if len(fields) != 5:
                raise ValueError(f"{name} has a different layout: {line[:85]}")
            if fields[3] not in codes:
                continue
            row = [s.strip() for s in next(reader([line.decode("latin1")]))]
            # Newer files have separate conversion factor indicators. 9 is standard.
            if row[4] or (len(row) > 16 and row[16] != "9"):
                continue
            key = row[0], row[1] + "-" + row[2], row[3]
            if key in wanted:
                yield key, (Decimal(row[5]), Decimal(row[6]))


def verify(directory):
    manifest = json.loads((directory / "locality-release.json").read_text())
    sample = directory / manifest["file"]
    digest = sha256(sample.read_bytes()).hexdigest()
    if digest != manifest["sha256"]:
        raise ValueError("CSV differs from export manifest")
    with sample.open(encoding="utf-8-sig", newline="") as src:
        rows = list(DictReader(src))
    by_key = {(r["year"], r["locality_id"], r["code"]): r for r in rows}
    localities = {row["locality_id"] for row in rows}
    if len(rows) != len(by_key) or len(localities) != 109 or len(rows) != 2 * 109 * 11:
        raise ValueError("Expected 109 localities, 11 codes and two years with unique keys")
    base = {}
    for period in ("26a", "26b", "26c", "26d", "27a"):
        path = directory / f"PFREV{period}.zip"
        found = {}
        for key, amounts in cms_rows(path, by_key):
            if found.setdefault(key, amounts) != amounts:
                raise ValueError(f"{period} has conflicting fees for {key}")
            if base.setdefault(key, amounts) != amounts:
                raise ValueError(f"Period change at {period} for {key}, date the rows before publishing")
        if period.endswith("a") and len(found) != len(rows) // 2:
            raise ValueError(f"{period} did not cover all requested rows")
        print(path.name, len(found), "matching rows", sha256(path.read_bytes()).hexdigest())
    for key, row in by_key.items():
        full, facility = base[key]
        for field, amount in (
            ("full_rate_usd", full),
            ("facility_rate_usd", facility),
            ("np_pa_85pct_usd", full * Decimal(".85")),
            ("lcsw_lmft_lpc_75pct_usd", full * Decimal(".75")),
        ):
            if Decimal(row[field]) != amount.quantize(Decimal(".01"), rounding=ROUND_HALF_UP):
                raise ValueError(f"Mismatch at {key}, {field}")
    print(len(rows) * 4, "amounts verified", digest)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
