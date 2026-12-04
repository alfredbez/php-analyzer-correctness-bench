# Correctness summary

- Run: `2026-12-04T18-40-50Z-phpstan-2.4.0-psalm-7.27.0`
- Started: 2026-12-04T18:40:50Z (UTC)
- phpstan: PHPStan - PHP Static Analysis Tool 2.4.0
- psalm: Psalm 7.27.0@9f975e58b1bce903057056221368dbe6dcf63e19
- mago: mago 1.63.2
- PHP: 8.5.12
- Cases: 155 (valid: 155)
- Runtime checks passed: 154/155

`agreement` = ok / judged, where judged = ok + false positives + false negatives + mixed. By-design divergences, tool errors, case errors and skips are excluded and listed separately.

| Tool | Cases | Judged | ok | FP | FN | mixed | by-design | tool error | case error | skipped | agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mago | 155 | 151 | 120 | 17 | 13 | 1 | 3 | 0 | 0 | 1 | 79.5% |
| phpstan | 155 | 151 | 138 | 4 | 9 | 0 | 3 | 0 | 0 | 1 | 91.4% |
| psalm | 155 | 153 | 127 | 16 | 8 | 2 | 1 | 0 | 0 | 1 | 83.0% |

## Per domain

| Domain | Tool | Cases | ok | FP | FN | by-design |
| --- | --- | --- | --- | --- | --- | --- |
| arrays | mago | 23 | 20 | 1 | 2 | 0 |
| assignability | mago | 24 | 21 | 1 | 2 | 0 |
| callables | mago | 12 | 9 | 3 | 0 | 0 |
| dead-code | mago | 10 | 7 | 0 | 2 | 1 |
| enums | mago | 6 | 5 | 1 | 0 | 0 |
| generics | mago | 12 | 10 | 1 | 1 | 0 |
| legacy-patterns | mago | 8 | 5 | 3 | 0 | 0 |
| narrowing | mago | 28 | 22 | 3 | 0 | 2 |
| nullability | mago | 19 | 13 | 4 | 1 | 0 |
| phpdoc-extensions | mago | 13 | 8 | 0 | 5 | 0 |
| arrays | phpstan | 23 | 21 | 0 | 1 | 1 |
| assignability | phpstan | 24 | 22 | 0 | 0 | 2 |
| callables | phpstan | 12 | 12 | 0 | 0 | 0 |
| dead-code | phpstan | 10 | 7 | 1 | 2 | 0 |
| enums | phpstan | 6 | 6 | 0 | 0 | 0 |
| generics | phpstan | 12 | 12 | 0 | 0 | 0 |
| legacy-patterns | phpstan | 8 | 7 | 1 | 0 | 0 |
| narrowing | phpstan | 28 | 25 | 1 | 2 | 0 |
| nullability | phpstan | 19 | 16 | 1 | 1 | 0 |
| phpdoc-extensions | phpstan | 13 | 10 | 0 | 3 | 0 |
| arrays | psalm | 23 | 20 | 2 | 1 | 0 |
| assignability | psalm | 24 | 21 | 2 | 1 | 0 |
| callables | psalm | 12 | 9 | 3 | 0 | 0 |
| dead-code | psalm | 10 | 6 | 0 | 4 | 0 |
| enums | psalm | 6 | 5 | 1 | 0 | 0 |
| generics | psalm | 12 | 11 | 1 | 0 | 0 |
| legacy-patterns | psalm | 8 | 5 | 1 | 1 | 0 |
| narrowing | psalm | 28 | 23 | 3 | 0 | 1 |
| nullability | psalm | 19 | 14 | 3 | 1 | 0 |
| phpdoc-extensions | psalm | 13 | 13 | 0 | 0 | 0 |

## Recorded by-design divergences

| Case | Tool | Reason | Citation |
| --- | --- | --- | --- |
| `dead-code/catch-never-thrown` | mago | Mago 1.60.2 implements dead-catch (introduced in 1.58.0) under [analyzer] check-dead-catch, but defaults both check-throws and check-dead-catch to false. Enabling both options in mago.toml emits dead-catch on this fixture. | https://mago.carthage.software/tools/analyzer/configuration |
| `narrowing/negated-instanceof-unrelated-class` | mago | Mago 1.57.0 analyzes a bare return as an expression. Unary Not negates the inferred instanceof result but does not invoke conditional diagnostics or assertion reconciliation. Its silence here is outside this warning's reporting scope; impossible instanceof conditions remain supported and must be tested separately. | https://github.com/carthage-software/mago/blob/1.57.0/crates/analyzer/src/expression/unary.rs#L86-L106 |
| `narrowing/redundant-instanceof-on-declared-class` | mago | Mago 1.57.0 infers literal true for this subtype test but does not emit redundant-condition on a bare returned instanceof. Its own parent-class fixture permits this expression without a diagnostic. Missing a warning here is a reporting-scope divergence, not failed subtype reasoning. | https://github.com/carthage-software/mago/blob/1.57.0/crates/analyzer/tests/cases/inheritance_instanceof_parent_class.php#L5-L17 |
| `arrays/array-key-for-string-key` | phpstan | PHPStan explicitly defines array-key as a permissive benevolent union rather than a strictly checked int|string alias. ArrayType normalizes that key to implicit mixed, and this baseline level-9 configuration leaves checkImplicitMixed disabled. Silence is therefore an excluded documented configuration-scope difference. An independent check with checkImplicitMixed: true emits argument.type on the unchanged fixture; the rule is implemented. | https://phpstan.org/config-reference#checkbenevolentuniontypes |
| `assignability/docblock-parameter-contravariance` | phpstan | In this baseline configuration PHPStan deliberately suppresses maybe-compatible PHPDoc override checks: reportMaybesInMethodSignatures defaults to false. MethodSignatureRule emits method.childParameterType for this narrowing only with that optional flag enabled. | https://github.com/phpstan/phpstan-src/blob/2c12dac5e4f8626c8a7cfc0b4bb9c5ce48d37c96/src/Rules/Methods/MethodSignatureRule.php#L155-L180 |
| `assignability/docblock-return-covariance` | phpstan | In this baseline configuration PHPStan deliberately suppresses maybe-compatible PHPDoc override checks: reportMaybesInMethodSignatures defaults to false. MethodSignatureRule emits method.childReturnType for this widening only with that optional flag enabled. This is an excluded configuration-scope difference, not evidence that PHPStan lacks the rule. | https://github.com/phpstan/phpstan-src/blob/2c12dac5e4f8626c8a7cfc0b4bb9c5ce48d37c96/src/Rules/Methods/MethodSignatureRule.php#L115-L131 |
| `narrowing/redundant-instanceof-on-declared-class` | psalm | Psalm 7.27.0 does not require RedundantCondition on a bare returned instanceof expression. Its standalone InstanceofAnalyzer assigns bool; conditional reconciliation is a separate reporting context. The file is 59 lines and contains no RedundantCondition or TypeDoesNotContainType emission. This exclusion concerns warning scope, not whether the expression is semantically always true. | https://github.com/vimeo/psalm/blob/7.27.0/src/Psalm/Internal/Analyzer/Statements/Expression/InstanceofAnalyzer.php#L24-L58 |
