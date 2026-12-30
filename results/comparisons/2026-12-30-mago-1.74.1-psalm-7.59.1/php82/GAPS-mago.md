# Gaps for mago

From run `php82` (mago 1.74.1, PHP 8.2.36).

Each entry is a case file a maintainer (or their agent) can run directly; the raw tool output of the run is in the run directory next to this report.

## `nullability/catalog-phpstan-0f19731e70a569c020bd` - false_positive

- rule class: `return.type`, domain: `nullability`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): impossible-condition@6, redundant-comparison@6
- reported but not justified: `impossible-condition@6`, `redundant-comparison@6`
- run it: `python3 harness/bench.py run --case nullability/catalog-phpstan-0f19731e70a569c020bd --tool mago` (case directory: `cases/nullability/catalog-phpstan-0f19731e70a569c020bd`)
