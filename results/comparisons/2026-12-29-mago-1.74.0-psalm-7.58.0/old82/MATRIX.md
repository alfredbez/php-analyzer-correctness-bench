# Correctness matrix

| Case | Domain | Rule class | Ground truth | mago | phpstan | psalm |
| --- | --- | --- | --- | --- | --- | --- |
| `nullability/catalog-phpstan-0f19731e70a569c020bd` | nullability | return.type | runtime_proof (runtime) | **FP** <sub>unexpected diagnostic(s): impossible-condition@6, redundant-compariso…</sub> | ok | ok |

Legend: `ok` matches the case, **FP** false positive, **FN** false negative, `n/a` by-design divergence, `ERR` tool error, `BAD` invalid case, `skip` not applicable.
