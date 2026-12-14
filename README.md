# CCNP Enterprise | EVE-NG practice

**[ENCOR 350-401](ENCOR/README.md)** · **[ENARSI 300-410](ENARSI/README.md)** · [Setup, sources and limitations](validation/SOURCES.md) · [Offline results](validation/results.txt)

Start with the configuration workbook, then open the independent troubleshooting lab on the same address plan. Keep Solutions closed until you have recorded your evidence. Integrated challenges are in ENCOR 16 and ENARSI 10.

| Track | Chapters | Configuration | Troubleshooting | Integrated | EVE import |
|---|---:|---:|---:|---:|---|
| ENCOR | 22 | 22 | 22 | 1 | [45 labs](eve-ng/CCNP-ENCOR-EVE.zip) |
| ENARSI | 12 | 12 | 12 | 1 | [25 labs](eve-ng/CCNP-ENARSI-EVE.zip) |

The packages use repository image names. Live EVE validation is pending. VPCS setup is manual. Check the optional XE dependency before starting ENCOR 15.

## Additional practice

| Collection | Exercises | Where to start |
|---|---:|---|
| Academy 2.0 | 230 | [Module downloads](academy-v2/README.md) · [Catalog](academy-v2/LAB-CATALOG.md) · [Coverage](academy-v2/BLUEPRINT.md) |
| Legacy | 111 | [Setup and downloads](eve-ng/README.md) · [Catalog](eve-ng/LAB-CATALOG.md) · [Capstone](FINAL-CAPSTONE.md) |

Keep the workbook and import package from the same collection. Chapter numbers and address plans differ across collections.

## Resources

- [Troubleshooting workflow](docs/TROUBLESHOOTING.md) · [Image compatibility](docs/IMAGE_COMPATIBILITY.md) · [Automation examples](automation/README.md)
- [ENCOR integrated challenge](ENCOR/Chapter-16/Integrated-Challenge.md) · [ENARSI integrated challenge](ENARSI/Chapter-10/Integrated-Challenge.md)
- Run `python3 scripts/check_all.py` from the repository root to verify all three collections offline. Use Python 3.10+ without optimization. These checks do not start devices.
