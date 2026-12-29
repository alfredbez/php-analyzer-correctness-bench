# Correctness summary

- Run: `old82`
- Started: 2026-12-29T08:47:17Z (UTC)
- phpstan: PHPStan - PHP Static Analysis Tool 2.4.1
- psalm: Psalm 7.28.0@05dedb9718df8f48111ebe7b53d69451b3bb63b7
- mago: mago 1.72.3
- PHP: 8.2.36
- Cases: 1 (valid: 1)
- Runtime checks passed: 1/1

`agreement` = ok / judged, where judged = ok + false positives + false negatives + mixed. By-design divergences, tool errors, case errors and skips are excluded and listed separately.

| Tool | Cases | Judged | ok | FP | FN | mixed | by-design | tool error | case error | skipped | agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mago | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0% |
| phpstan | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |
| psalm | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100.0% |

## Per domain

| Domain | Tool | Cases | ok | FP | FN | by-design |
| --- | --- | --- | --- | --- | --- | --- |
| nullability | mago | 1 | 0 | 1 | 0 | 0 |
| nullability | phpstan | 1 | 1 | 0 | 0 | 0 |
| nullability | psalm | 1 | 1 | 0 | 0 | 0 |
