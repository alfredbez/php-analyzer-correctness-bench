# Correctness summary

- Run: `historical`
- Started: 2026-12-30T21:55:12Z (UTC)
- mago: mago 1.74.0
- PHP: 8.5.13
- Cases: 156 (valid: 156)
- Runtime checks passed: 155/156

`agreement` = ok / judged, where judged = ok + false positives + false negatives + mixed. By-design divergences, tool errors, case errors and skips are excluded and listed separately.

| Tool | Cases | Judged | ok | FP | FN | mixed | by-design | tool error | case error | skipped | agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mago | 156 | 152 | 123 | 15 | 13 | 1 | 3 | 0 | 0 | 1 | 80.9% |

## Per domain

| Domain | Tool | Cases | ok | FP | FN | by-design |
| --- | --- | --- | --- | --- | --- | --- |
| arrays | mago | 23 | 20 | 1 | 2 | 0 |
| assignability | mago | 25 | 22 | 1 | 2 | 0 |
| callables | mago | 12 | 10 | 2 | 0 | 0 |
| dead-code | mago | 10 | 7 | 0 | 2 | 1 |
| enums | mago | 6 | 5 | 1 | 0 | 0 |
| generics | mago | 12 | 10 | 1 | 1 | 0 |
| legacy-patterns | mago | 8 | 6 | 2 | 0 | 0 |
| narrowing | mago | 28 | 22 | 3 | 0 | 2 |
| nullability | mago | 19 | 13 | 4 | 1 | 0 |
| phpdoc-extensions | mago | 13 | 8 | 0 | 5 | 0 |

## Recorded by-design divergences

| Case | Tool | Reason | Citation |
| --- | --- | --- | --- |
| `dead-code/catch-never-thrown` | mago | Mago 1.60.2 implements dead-catch (introduced in 1.58.0) under [analyzer] check-dead-catch, but defaults both check-throws and check-dead-catch to false. Enabling both options in mago.toml emits dead-catch on this fixture. | https://mago.carthage.software/tools/analyzer/configuration |
| `narrowing/negated-instanceof-unrelated-class` | mago | Mago 1.57.0 analyzes a bare return as an expression. Unary Not negates the inferred instanceof result but does not invoke conditional diagnostics or assertion reconciliation. Its silence here is outside this warning's reporting scope; impossible instanceof conditions remain supported and must be tested separately. | https://github.com/carthage-software/mago/blob/1.57.0/crates/analyzer/src/expression/unary.rs#L86-L106 |
| `narrowing/redundant-instanceof-on-declared-class` | mago | Mago 1.57.0 infers literal true for this subtype test but does not emit redundant-condition on a bare returned instanceof. Its own parent-class fixture permits this expression without a diagnostic. Missing a warning here is a reporting-scope divergence, not failed subtype reasoning. | https://github.com/carthage-software/mago/blob/1.57.0/crates/analyzer/tests/cases/inheritance_instanceof_parent_class.php#L5-L17 |
