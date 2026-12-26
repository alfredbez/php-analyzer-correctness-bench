# Review of false positives and false negatives

The December 6 snapshot had 69 tool disagreements across 42 distinct fixtures on PHP 8.5.13.
The December 26 run retains 68 across 42 fixtures. Each mixed result counts once.
The verdicts measure the documented baseline, including annotation and warning policies.
The [Mago](stable/GAPS-mago.md), [PHPStan](stable/GAPS-phpstan.md) and
[Psalm](stable/GAPS-psalm.md) logs list individual diagnostics and reproduction commands.

## Changes checked against the source

- Mago 1.70.0 accepts the callback in a list of string callbacks. Mago 1.65.0 reported a mixed argument on line 10. The fixture and its expectation are unchanged.
- For [covariance](../../../cases/generics/covariant-template-in-write-position/case.json), the same diagnostic moved from the signature to the preceding parameter annotation. The matcher allows a one-line offset and still checks the code and message. The negative control on the widening call remains in place.
- For the [class switch](../../../cases/narrowing/catalog-mago-213d169182afe4bafef8/case.json), both final classes return in their respective branches. Mago now correctly reports the unreachable fallback. Only that code on line 10 is allowed, alongside PHPStan’s equivalent allowance.

Both profiles ran again after the expectation review. No PHP source changed.
PHPStan 2.4.1 and Psalm 7.28.0 emitted the same diagnostics as in the December 6 snapshot.

## PHP 8.2 control

The [date modifier](../../../cases/nullability/catalog-phpstan-0f19731e70a569c020bd/case.json)
only applies through PHP 8.2. On PHP 8.2.36, an invalid modifier can return false.
[Mago 1.65.0](old82/GAPS-mago.md) and [Mago 1.70.0](php82/GAPS-mago.md)
both flag the necessary check as impossible and redundant. [PHPStan and Psalm](php82/SUMMARY.md)
accept it. These results are separate from the 8.5 totals.

## Rechecked fixtures on PHP 8.5.13

| Criterion | Mago | PHPStan | Psalm | Review |
| --- | --- | --- | --- | --- |
| [arrays/change-key-case-shape](../../../cases/arrays/catalog-phpstan-3df530270084e3d904a0/case.json) | FP | ok | FP | Uppercasing changes foo to FOO and preserves the integer key and both values. |
| [arrays/independent-array-key-guards](../../../cases/arrays/catalog-psalm-13be39b2d9591fa1a9e5/case.json) | FN | ok | ok | A nonempty mixed value can still be an illegal array key. A failed lookup in the second array gives no key guarantee for the first. |
| [arrays/multisort-optional-column-length](../../../cases/arrays/catalog-psalm-59b1c78bfa12967fb1ac/case.json) | FN | FN | FN | An absent y field shortens the extracted column and can make array_multisort reject the input lengths. |
| [arrays/uninitialized-array-offset-autovivification](../../../cases/arrays/uninitialized-array-offset-autovivification/case.json) | ok | ok | FP | The first offset assignment creates the array and both keys exist before the read. |
| [assignability/anonymous-class-distinct-identities](../../../cases/assignability/catalog-phpstan-abc5fa1b77dc14531ca8/case.json) | FP | ok | ok | The two anonymous classes are distinct even on one line. The first property holds an integer and the second a string. |
| [assignability/abs-bounded-integer](../../../cases/assignability/catalog-phpstan-bef8ffa161779c8ea9bd/case.json) | ok | ok | FP | The absolute value of an integer from −9 through 9 lies between 0 and 9. |
| [assignability/bitwise-not-boolean-operand](../../../cases/assignability/catalog-psalm-2ed1be42908ccc536dd5/case.json) | FN | ok | ok | Bitwise negation accepts integers and strings. Both boolean inputs throw. |
| [assignability/asymmetric-property-override](../../../cases/assignability/catalog-psalm-7597f481858da256f914/case.json) | ok | ok | FP | The visibility violation is detected. Psalm also requests an Override attribute, a separate policy warning. |
| [assignability/static-private-property-access](../../../cases/assignability/static-private-property-access/case.json) | FN | ok | FN | Late static binding selects the subclass’s private property, which the base method cannot read. |
| [callables/closure-bind-nullable-object](../../../cases/callables/catalog-phpstan-554b2c43131257c0d354/case.json) | FP | ok | FP | Binding to null leaves the closure without a receiver. The isset guard handles that path. |
| [callables/immediate-arrow-parameter-inference](../../../cases/callables/catalog-phpstan-6931357e80bcf4ac18ca/case.json) | FP | ok | FP | The immediate call supplies an integer to the otherwise untyped parameter. |
| [callables/array-contextual-closure-parameters](../../../cases/callables/catalog-phpstan-71ff2ec3ba7e1627cfa7/case.json) | FP → ok | ok | FP | The callable list supplies the string parameter type. Mago now accepts strlen on that parameter. |
| [dead-code/exhaustive-switch-default](../../../cases/dead-code/catalog-mago-c0e93f2edb2c2610c6e8/case.json) | ok | FN | FN | Both allowed literals return before the default arm. This expectation depends on the declared literal union. |
| [dead-code/redundant-object-cast](../../../cases/dead-code/catalog-psalm-2e01e321c4dcfa1729a2/case.json) | ok | FN | ok | Casting an existing object to object preserves identity. This is a redundancy check. |
| [dead-code/catch-never-thrown](../../../cases/dead-code/catch-never-thrown/case.json) | excluded | ok | FN | The protected arithmetic cannot throw the caught domain exception. Warning policy differs between tools. |
| [dead-code/catch-never-thrown-in-union](../../../cases/dead-code/catch-never-thrown-in-union/case.json) | FN | ok | FN | Only one exception in the catch union can be thrown. The other member is redundant. |
| [dead-code/finally-assignment-always-runs](../../../cases/dead-code/finally-assignment-always-runs/case.json) | ok | FP | ok | The inner finally sets the flag before execution reaches the outer handler. |
| [dead-code/unreachable-after-exhaustive-elseif](../../../cases/dead-code/unreachable-after-exhaustive-elseif/case.json) | FN | ok | FN | The two boolean branches both return, so execution cannot reach the final return. |
| [enums/try-from-result-nullability](../../../cases/enums/try-from-result-nullability/case.json) | FP | ok | FP | The known backing value resolves to a case. Only the unrestricted string can yield null. |
| [generics/template-array-shape-key](../../../cases/generics/catalog-phpstan-28d71ec402e5aaedb00e/case.json) | FP | ok | FP | The baseline treats the template as the shape key. A literal reading of TKey is a PHPDoc dialect difference. |
| [generics/trait-generic-base-class-argument-type](../../../cases/generics/trait-generic-base-class-argument-type/case.json) | FN | ok | ok | The specialized repository accepts orders. The trait forwards a wider entity type to its persist method. |
| [legacy-patterns/extract-disjunctive-empty-guard](../../../cases/legacy-patterns/catalog-mago-af46b0f735b875e1a546/case.json) | FP | ok | ok | The supplied shape guarantees a list after extract even when the compound guard is false. |
| [legacy-patterns/allow-dynamic-properties-attribute](../../../cases/legacy-patterns/catalog-psalm-6c129980869ba963c7aa/case.json) | ok | FP | FP | AllowDynamicProperties permits this write at runtime. Static property declaration policies can still warn. |
| [legacy-patterns/count-on-iterable](../../../cases/legacy-patterns/count-on-iterable/case.json) | ok | ok | mixed | Psalm detects the risk but reports a definite mismatch. Arrays satisfy count and some iterables do not. |
| [legacy-patterns/loose-comparison-with-zero](../../../cases/legacy-patterns/loose-comparison-with-zero/case.json) | ok | ok | FN | On PHP 8, comparing the nonnumeric string abc with zero cannot succeed. |
| [legacy-patterns/out-parameter-undefined-variable](../../../cases/legacy-patterns/out-parameter-undefined-variable/case.json) | FP | ok | ok | preg_match fills its output parameter by reference. The successful branch can read it without initialization. |
| [narrowing/get-class-truthy](../../../cases/narrowing/catalog-mago-3c721332594e39bdab90/case.json) | ok | FN | ok | The runtime class name is nonempty, so the false path is unreachable. |
| [narrowing/throwable-exception-complement](../../../cases/narrowing/catalog-phpstan-13d11cb24c0ac0aec4c0/case.json) | FP | ok | FP | PHP throwable objects outside the Exception hierarchy belong to the Error hierarchy. |
| [narrowing/conditional-boolean-assertion](../../../cases/narrowing/catalog-phpstan-2a3506b6815e78d94aa5/case.json) | FP | FP | FP | A normal return proves strict equality with the boolean argument. This requires reasoning across the call. |
| [narrowing/catalog-final-class-subclass-guard](../../../cases/narrowing/catalog-psalm-cd294fcb8e014ab18e3e/case.json) | mixed | FN | mixed | A final class has no proper subclass. Neither the annotation warning nor the unsafe construction warning identifies the impossible guard. |
| [narrowing/catalog-class-string-equality](../../../cases/narrowing/catalog-psalm-de14e6754f8edfa65da8/case.json) | FP | ok | FP | Equality with Known::class establishes a valid class name before instantiation. |
| [nullability/foreach-offset-null-replacement](../../../cases/nullability/catalog-phpstan-306c280bb8a6ca46a961/case.json) | ok | ok | FP | Each null offset is replaced during iteration. No null value survives the loop. |
| [nullability/date-format-literal-result](../../../cases/nullability/catalog-phpstan-3df7186a1b833d024d52/case.json) | FP | FP | FP | The supplied date matches the exact format. A general false return remains possible for other strings. |
| [nullability/dom-named-attribute-guard](../../../cases/nullability/catalog-phpstan-5d813bb8b104d0c619ca/case.json) | FP | ok | ok | The fixture takes a DOMElement and guards the named item before reading its value. |
| [nullability/date-create-literal-result](../../../cases/nullability/catalog-phpstan-d1f39552939e65fa35c3/case.json) | FP | ok | FP | The fixed valid date parses successfully even though arbitrary strings can fail. |
| [nullability/repeat-pure-getter-narrowing](../../../cases/nullability/catalog-phpstan-f1455a36807cc2badc75/case.json) | FP | ok | ok | The simple getter reads the same property twice with no intervening write. |
| [nullability/catalog-doc-native-nullable-conflict](../../../cases/nullability/catalog-psalm-c517a982a06f57ea084b/case.json) | FN | FN | FN | The native nullable return allows a path that violates the narrower non-null PHPDoc promise. |
| [phpdoc-extensions/malformed-param-union](../../../cases/phpdoc-extensions/catalog-mago-d86bc7b7eabe71006e0c/case.json) | FN | ok | ok | The trailing union separator has no right operand. The control supplies a complete type. |
| [phpdoc-extensions/malformed-alias-type](../../../cases/phpdoc-extensions/catalog-psalm-2d4ae8911311e23b45da/case.json) | FN | FN | ok | The alias contains an unmatched closing angle bracket. Alias support depends on the PHPDoc dialect. |
| [phpdoc-extensions/duplicate-return-tag](../../../cases/phpdoc-extensions/catalog-psalm-7a3fdc7ca8bd3d5091c3/case.json) | FN | FN | ok | Two identical return declarations are redundant. This is a documentation rule. |
| [phpdoc-extensions/catalog-duplicate-param](../../../cases/phpdoc-extensions/catalog-psalm-a02980c52843949bdecb/case.json) | FN | FN | ok | The same parameter is documented twice. The single-tag control is valid. |
| [phpdoc-extensions/param-tag-missing-variable](../../../cases/phpdoc-extensions/param-tag-missing-variable/case.json) | FN | ok | ok | The param tag omits the variable name. Some parsers accept positional documentation. |
