# Correctness summary

- Run: `old82`
- Started: 2026-12-26T11:41:10Z (UTC)
- mago: mago 1.65.0
- PHP: 8.2.36
- Cases: 1 (valid: 1)
- Runtime checks passed: 1/1

`agreement` = ok / judged, where judged = ok + false positives + false negatives + mixed. By-design divergences, tool errors, case errors and skips are excluded and listed separately.

| Tool | Cases | Judged | ok | FP | FN | mixed | by-design | tool error | case error | skipped | agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mago | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0% |

## Per domain

| Domain | Tool | Cases | ok | FP | FN | by-design |
| --- | --- | --- | --- | --- | --- | --- |
| nullability | mago | 1 | 0 | 1 | 0 | 0 |
