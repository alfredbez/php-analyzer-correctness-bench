# Gaps for psalm

From run `2026-12-04T18-40-50Z-phpstan-2.4.0-psalm-7.27.0` (Psalm 7.27.0@9f975e58b1bce903057056221368dbe6dcf63e19, PHP 8.5.12).

Each entry is a case file a maintainer (or their agent) can run directly; the raw tool output of the run is in the run directory next to this report.

## `arrays/catalog-phpstan-3df530270084e3d904a0` - false_positive

- rule class: `return.type`, domain: `arrays`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): InvalidReturnStatement@8, InvalidReturnType@6
- reported but not justified: `InvalidReturnStatement@8`, `InvalidReturnType@6`
- run it: `python3 harness/bench.py run --case arrays/catalog-phpstan-3df530270084e3d904a0 --tool psalm` (case directory: `cases/arrays/catalog-phpstan-3df530270084e3d904a0`)

## `arrays/catalog-psalm-59b1c78bfa12967fb1ac` - false_negative

- rule class: `argument.type`, domain: `arrays`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): InvalidArgument
- missing: `InvalidArgument`
- run it: `python3 harness/bench.py run --case arrays/catalog-psalm-59b1c78bfa12967fb1ac --tool psalm` (case directory: `cases/arrays/catalog-psalm-59b1c78bfa12967fb1ac`)

## `arrays/uninitialized-array-offset-autovivification` - false_positive

- rule class: `undefined-variable`, domain: `arrays`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): MixedReturnTypeCoercion@16, MixedReturnTypeCoercion@8, PossiblyUndefinedVariable@12
- reported but not justified: `MixedReturnTypeCoercion@16`, `MixedReturnTypeCoercion@8`, `PossiblyUndefinedVariable@12`
- run it: `python3 harness/bench.py run --case arrays/uninitialized-array-offset-autovivification --tool psalm` (case directory: `cases/arrays/uninitialized-array-offset-autovivification`)

## `assignability/catalog-phpstan-bef8ffa161779c8ea9bd` - false_positive

- rule class: `return.type`, domain: `assignability`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): InvalidReturnStatement@8, InvalidReturnType@6
- reported but not justified: `InvalidReturnStatement@8`, `InvalidReturnType@6`
- run it: `python3 harness/bench.py run --case assignability/catalog-phpstan-bef8ffa161779c8ea9bd --tool psalm` (case directory: `cases/assignability/catalog-phpstan-bef8ffa161779c8ea9bd`)

## `assignability/catalog-psalm-7597f481858da256f914` - false_positive

- rule class: `OverriddenPropertyAccess`, domain: `assignability`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): MissingOverrideAttribute@6
- reported but not justified: `MissingOverrideAttribute@6`
- run it: `python3 harness/bench.py run --case assignability/catalog-psalm-7597f481858da256f914 --tool psalm` (case directory: `cases/assignability/catalog-psalm-7597f481858da256f914`)

## `assignability/static-private-property-access` - false_negative

- rule class: `staticClassAccess.privateProperty`, domain: `assignability`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): InaccessibleProperty
- missing: `InaccessibleProperty`
- run it: `python3 harness/bench.py run --case assignability/static-private-property-access --tool psalm` (case directory: `cases/assignability/static-private-property-access`)

## `callables/catalog-phpstan-554b2c43131257c0d354` - false_positive

- rule class: `return.type`, domain: `callables`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): InvalidScope@6, MixedReturnStatement@6
- reported but not justified: `InvalidScope@6`, `MixedReturnStatement@6`
- run it: `python3 harness/bench.py run --case callables/catalog-phpstan-554b2c43131257c0d354 --tool psalm` (case directory: `cases/callables/catalog-phpstan-554b2c43131257c0d354`)

## `callables/catalog-phpstan-6931357e80bcf4ac18ca` - false_positive

- rule class: `return.type`, domain: `callables`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): MissingClosureParamType@4, MixedReturnStatement@4
- reported but not justified: `MissingClosureParamType@4`, `MixedReturnStatement@4`
- run it: `python3 harness/bench.py run --case callables/catalog-phpstan-6931357e80bcf4ac18ca --tool psalm` (case directory: `cases/callables/catalog-phpstan-6931357e80bcf4ac18ca`)

## `callables/catalog-phpstan-71ff2ec3ba7e1627cfa7` - false_positive

- rule class: `return.type`, domain: `callables`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): MissingClosureParamType@10, MixedArgument@10
- reported but not justified: `MissingClosureParamType@10`, `MixedArgument@10`
- run it: `python3 harness/bench.py run --case callables/catalog-phpstan-71ff2ec3ba7e1627cfa7 --tool psalm` (case directory: `cases/callables/catalog-phpstan-71ff2ec3ba7e1627cfa7`)

## `dead-code/catalog-mago-c0e93f2edb2c2610c6e8` - false_negative

- rule class: `unreachable-code`, domain: `dead-code`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): ParadoxicalCondition
- missing: `ParadoxicalCondition`
- run it: `python3 harness/bench.py run --case dead-code/catalog-mago-c0e93f2edb2c2610c6e8 --tool psalm` (case directory: `cases/dead-code/catalog-mago-c0e93f2edb2c2610c6e8`)

## `dead-code/catch-never-thrown` - false_negative

- rule class: `catch.neverThrown`, domain: `dead-code`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): UnusedCatch
- missing: `UnusedCatch`
- run it: `python3 harness/bench.py run --case dead-code/catch-never-thrown --tool psalm` (case directory: `cases/dead-code/catch-never-thrown`)

## `dead-code/catch-never-thrown-in-union` - false_negative

- rule class: `catch.neverThrown`, domain: `dead-code`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): UnusedCatch
- missing: `UnusedCatch`
- run it: `python3 harness/bench.py run --case dead-code/catch-never-thrown-in-union --tool psalm` (case directory: `cases/dead-code/catch-never-thrown-in-union`)

## `dead-code/unreachable-after-exhaustive-elseif` - false_negative

- rule class: `deadCode.unreachable`, domain: `dead-code`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): UnevaluatedCode
- missing: `UnevaluatedCode`
- run it: `python3 harness/bench.py run --case dead-code/unreachable-after-exhaustive-elseif --tool psalm` (case directory: `cases/dead-code/unreachable-after-exhaustive-elseif`)

## `enums/try-from-result-nullability` - false_positive

- rule class: `argument.type`, domain: `enums`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): PossiblyNullArgument@20
- reported but not justified: `PossiblyNullArgument@20`
- run it: `python3 harness/bench.py run --case enums/try-from-result-nullability --tool psalm` (case directory: `cases/enums/try-from-result-nullability`)

## `generics/catalog-phpstan-28d71ec402e5aaedb00e` - false_positive

- rule class: `return.type`, domain: `generics`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): InvalidArrayOffset@10, LessSpecificReturnStatement@9, MixedReturnStatement@10, MoreSpecificReturnType@7
- reported but not justified: `InvalidArrayOffset@10`, `LessSpecificReturnStatement@9`, `MixedReturnStatement@10`, `MoreSpecificReturnType@7`
- run it: `python3 harness/bench.py run --case generics/catalog-phpstan-28d71ec402e5aaedb00e --tool psalm` (case directory: `cases/generics/catalog-phpstan-28d71ec402e5aaedb00e`)

## `legacy-patterns/catalog-psalm-6c129980869ba963c7aa` - false_positive

- rule class: `property.notFound`, domain: `legacy-patterns`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): UndefinedPropertyAssignment@7
- reported but not justified: `UndefinedPropertyAssignment@7`
- run it: `python3 harness/bench.py run --case legacy-patterns/catalog-psalm-6c129980869ba963c7aa --tool psalm` (case directory: `cases/legacy-patterns/catalog-psalm-6c129980869ba963c7aa`)

## `legacy-patterns/count-on-iterable` - mixed

- rule class: `argument.type`, domain: `legacy-patterns`
- ground truth basis: `runtime_proof`
- what the tool did: missing PossiblyInvalidArgument; unexpected InvalidArgument@17
- missing: `PossiblyInvalidArgument`
- reported but not justified: `InvalidArgument@17`
- run it: `python3 harness/bench.py run --case legacy-patterns/count-on-iterable --tool psalm` (case directory: `cases/legacy-patterns/count-on-iterable`)

## `legacy-patterns/loose-comparison-with-zero` - false_negative

- rule class: `impossible-condition`, domain: `legacy-patterns`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): TypeDoesNotContainType
- missing: `TypeDoesNotContainType`
- run it: `python3 harness/bench.py run --case legacy-patterns/loose-comparison-with-zero --tool psalm` (case directory: `cases/legacy-patterns/loose-comparison-with-zero`)

## `narrowing/catalog-phpstan-13d11cb24c0ac0aec4c0` - false_positive

- rule class: `return.type`, domain: `narrowing`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): LessSpecificReturnStatement@6, MoreSpecificReturnType@4
- reported but not justified: `LessSpecificReturnStatement@6`, `MoreSpecificReturnType@4`
- run it: `python3 harness/bench.py run --case narrowing/catalog-phpstan-13d11cb24c0ac0aec4c0 --tool psalm` (case directory: `cases/narrowing/catalog-phpstan-13d11cb24c0ac0aec4c0`)

## `narrowing/catalog-phpstan-2a3506b6815e78d94aa5` - false_positive

- rule class: `return.type`, domain: `narrowing`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): MixedReturnStatement@10
- reported but not justified: `MixedReturnStatement@10`
- run it: `python3 harness/bench.py run --case narrowing/catalog-phpstan-2a3506b6815e78d94aa5 --tool psalm` (case directory: `cases/narrowing/catalog-phpstan-2a3506b6815e78d94aa5`)

## `narrowing/catalog-psalm-cd294fcb8e014ab18e3e` - mixed

- rule class: `impossible-condition`, domain: `narrowing`
- ground truth basis: `runtime_proof`
- what the tool did: missing TypeDoesNotContainType; unexpected UnsafeInstantiation@8
- missing: `TypeDoesNotContainType`
- reported but not justified: `UnsafeInstantiation@8`
- run it: `python3 harness/bench.py run --case narrowing/catalog-psalm-cd294fcb8e014ab18e3e --tool psalm` (case directory: `cases/narrowing/catalog-psalm-cd294fcb8e014ab18e3e`)

## `narrowing/catalog-psalm-de14e6754f8edfa65da8` - false_positive

- rule class: `argument.type`, domain: `narrowing`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): MixedMethodCall@5
- reported but not justified: `MixedMethodCall@5`
- run it: `python3 harness/bench.py run --case narrowing/catalog-psalm-de14e6754f8edfa65da8 --tool psalm` (case directory: `cases/narrowing/catalog-psalm-de14e6754f8edfa65da8`)

## `nullability/catalog-phpstan-306c280bb8a6ca46a961` - false_positive

- rule class: `return.type`, domain: `nullability`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): InvalidReturnStatement@13, InvalidReturnType@6
- reported but not justified: `InvalidReturnStatement@13`, `InvalidReturnType@6`
- run it: `python3 harness/bench.py run --case nullability/catalog-phpstan-306c280bb8a6ca46a961 --tool psalm` (case directory: `cases/nullability/catalog-phpstan-306c280bb8a6ca46a961`)

## `nullability/catalog-phpstan-3df7186a1b833d024d52` - false_positive

- rule class: `return.type`, domain: `nullability`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): FalsableReturnStatement@5, InvalidFalsableReturnType@4
- reported but not justified: `FalsableReturnStatement@5`, `InvalidFalsableReturnType@4`
- run it: `python3 harness/bench.py run --case nullability/catalog-phpstan-3df7186a1b833d024d52 --tool psalm` (case directory: `cases/nullability/catalog-phpstan-3df7186a1b833d024d52`)

## `nullability/catalog-phpstan-d1f39552939e65fa35c3` - false_positive

- rule class: `return.type`, domain: `nullability`
- ground truth basis: `runtime_proof`
- what the tool did: unexpected diagnostic(s): FalsableReturnStatement@4, InvalidFalsableReturnType@4
- reported but not justified: `FalsableReturnStatement@4`, `InvalidFalsableReturnType@4`
- run it: `python3 harness/bench.py run --case nullability/catalog-phpstan-d1f39552939e65fa35c3 --tool psalm` (case directory: `cases/nullability/catalog-phpstan-d1f39552939e65fa35c3`)

## `nullability/catalog-psalm-c517a982a06f57ea084b` - false_negative

- rule class: `return.type`, domain: `nullability`
- ground truth basis: `runtime_proof`
- what the tool did: missing required diagnostic(s): NullableReturnStatement
- missing: `NullableReturnStatement`
- run it: `python3 harness/bench.py run --case nullability/catalog-psalm-c517a982a06f57ea084b --tool psalm` (case directory: `cases/nullability/catalog-psalm-c517a982a06f57ea084b`)
