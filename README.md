# SpecDriftLedgerThreeDays

[![make.fun · u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/nonicon/SpecDriftLedgerThreeDays/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/nonicon/SpecDriftLedgerThreeDays/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

The guest book of Spec Drift Ledger, a small shop that turns two
OpenAPI files into a plain-language ledger of contract changes and a
ready-to-paste migration note, kept at the counter for three days
while its founder is away.

`main.py` is a dependency-free Python program. It writes the guest
book — the shop, what it sells, and each day's visit under its stamp:
what Nora said, what the shop answered, and what she thought of it —
to `entry.txt` in the output directory (`OUTPUT_DIR`, default
`/output`).

Run it with:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Day one is kept so far: Nora asked whether the migration note for
the widower at number 14, whose booking app lost forty orders when a
field called `phone` was renamed on Tuesday, would come back the
same day as plain text. The shop said yes, kept the dates on the
back of his two spec files, and named its price: US$39 for the pair,
nothing more. She returns for day two, and the book grows with her.
