# PHP analyzer correctness benchmark

A low-cost, broad comparison of PHPStan, Psalm and Mago behavior.
**Not every benchmark expectation is desirable for every tool.** Warning policy,
legacy compatibility and annotation dialects are legitimate discussion points.

Browse the [examples and results](https://alfredbez.github.io/php-analyzer-correctness-bench/).

Each case is a small Composer project with an explicit baseline, sources and
runtime controls where applicable. FP and FN record disagreements with that
baseline, not necessarily implementation defects. This is not an overall ranking,
a real-project defect rate or a prescribed feature roadmap.

```
python3 harness/bench.py doctor            # which environment and tool versions
python3 harness/bench.py list              # the corpus
python3 harness/bench.py validate          # enforce the case contract
python3 harness/bench.py run --jobs 2      # run everything, write results/latest
python3 harness/bench.py run --case narrowing/is-int-on-string
```

Requirements: Docker (or a host PHP 8.2+), Python 3.10+, `tools/install.sh`
having pinned the analyzers into `tools/bin/`.
Dependency-backed cases also need PHP ZIP support or `unzip` in that runtime.
The installer prepares their locked Composer dependencies; lock files are part
of the corpus fingerprint.

For the [19 November 2026 PHP security release](https://www.php.net/archive/2026.php),
use PHP 8.2.36, 8.3.37, 8.4.28 or 8.5.13, depending on the series under test.
On Docker hosts, pull the relevant series image (for example, `docker pull php:8.3-cli`)
and recreate any idle benchmark container on that image. Restarting an existing
container does not update its image. Run `python3 harness/bench.py doctor` to check
the PHP version used for new runs. Leave historical reports unchanged.

Running a newer release without touching the pins:
`BENCH_TOOL_MAGO=/path/to/mago python3 harness/bench.py run --label drift`.
The same override exists for `BENCH_TOOL_PHPSTAN` and `BENCH_TOOL_PSALM`.
The report probes the selected binary, so its recorded version matches the run.
The nightly drift workflow uses `tools/install.sh --latest` in its fresh checkout.
Locally, use an out-of-tree `BENCH_TOOLS_DIR` to preserve the pinned binaries.

## Reports and version comparisons

The public report presents the checked-in reviewed comparison, not unreviewed
nightly results. The benchmark measures analyzer behavior without opening
upstream issues or pull requests.

The initial target is 120 semantic criteria, not 120 parameter variants.
`factory/catalog.json` lists 122 selected leads from Psalm, PHPStan and historical
Mago probes. `factory/assessment.json` accounts for every lead: a measured reduced
probe, coverage by an existing case, or an explicit deferral. Neither inventory
nor assessment implies exhaustive review of the upstream suites. Run
`python3 factory/catalog.py check` to verify the source-to-case mappings.

The October 24 update adds two independent criteria, bringing the corpus to 144
cases and 129 declared criteria. It refreshes the ordinary pins to Mago 1.58.2,
Psalm 6.20.1 and PHPStan 2.3.1, and retains 80 additional public-source leads as
explicitly unreviewed. Pzoom is an opt-in fourth tool, currently blocked by an
embedded-stub parse error. It has no valid quality score.
These local results do not replace the published comparison automatically.

To rerun the checked-in historical release and fixed-main comparison on identical
source bytes and PHP, without modifying the ordinary analyzer pins:

```
python3 tools/prepare-mago.py --config tools/mago-matrix.json
BENCH_PHP_IMAGE=php:8.4-cli python3 harness/compare.py --out results/comparisons/my-review
python3 harness/site.py --comparison results/comparisons/my-review/comparison.json --out results/comparisons/my-review/index.html
```

Preparing main needs Git, Cargo and the Rust toolchain required by its pinned
source. Release downloads currently target Linux x86_64. Main is built with the
recorded build profile; these measurements cannot support speed claims.
The output directory must be new, so measurements never overwrite one another.

Open `index.html` locally: it is a self-contained offline report with search,
domain and defect filters, version transitions, source fixtures, runtime checks,
expectations and measured diagnostics. It makes no external resource requests.
PHP examples have per-file copy buttons and links to the online playgrounds.
Cases that require extra files or dependencies are marked for local reproduction.
`comparison.json` is the machine-readable evidence bundle. Failed measurements,
changed corpora and policy exclusions cannot become fixes or regressions.

The [2026-12-04 PHPStan 2.4.0 and Psalm 7.27.0 comparison snapshot](results/comparisons/2026-12-04-phpstan-2.4.0-psalm-7.27.0/index.html)
([markdown summary](results/comparisons/2026-12-04-phpstan-2.4.0-psalm-7.27.0/COMPARISON.md)) measures
Mago `1.62.0` (`historical`) and Mago `1.63.2` (`stable`) alongside PHPStan
`2.4.0` and Psalm `7.27.0` across all 155 cases on identical source bytes using
the native runner (`PHP 8.5.12`). Download the HTML to use it offline.

| Profile | Source | Observed `--version` | Judged | ok | FP | FN | mixed | by-design | skipped | agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mago 1.62.0 | `1.62.0` | `mago 1.62.0` | 151 | 120 | 17 | 13 | 1 | 3 | 1 | 79.5% |
| Mago 1.63.2 · stable | `1.63.2` | `mago 1.63.2` | 151 | 120 | 17 | 13 | 1 | 3 | 1 | 79.5% |

The `stable` profile also carries the ordinary analyzer pins:

| Analyzer | Pin | Judged | ok | FP | FN | mixed | by-design | skipped | agreement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PHPStan | `2.4.0` | 151 | 138 | 4 | 9 | 0 | 3 | 1 | 91.4% |
| Psalm | `7.27.0` | 153 | 127 | 16 | 8 | 2 | 1 | 1 | 83.0% |
| Mago | `1.63.2` | 151 | 120 | 17 | 13 | 1 | 3 | 1 | 79.5% |

- **Analyzer pin bump (PHPStan `2.4.0`, Psalm `7.27.0`): 8 fixes, 2 regressions, 2 reclassifications.**
  PHPStan `2.4.0` now reports the inherited set-visibility narrowing in
  `assignability/catalog-psalm-7597f481858da256f914` as `property.setVisibility`
  and closes that false negative. Psalm `7.27.0` closes seven rows:
  `arrays/catalog-psalm-540e6672f974be8ec019`,
  `generics/catalog-phpstan-d2ee700fdda5c0e356e9`,
  `generics/catalog-psalm-a8cb5b46f221852f2145`,
  `legacy-patterns/simplexml-element-property-access`,
  `nullability/catalog-phpstan-3ecb74a1fba6668eac61`,
  `nullability/catalog-phpstan-5d813bb8b104d0c619ca` and
  `phpdoc-extensions/catalog-psalm-53ae3931e59580d6f84c`.
- **Regressed on the new pins (2 cases):**
  `assignability/catalog-psalm-7597f481858da256f914` gains a Psalm
  `MissingOverrideAttribute` because Psalm `7.27.0` gates its
  `ensureOverrideAttribute` check on the analysed PHP version, which it infers
  from the runtime (8.5) and not from the fixture's declared `>=8.4`.
  `legacy-patterns/count-on-iterable` moves from a Psalm false negative to
  `mixed`: `7.27.0` detects the hazard but reports a definite `InvalidArgument`
  for the whole `iterable` instead of `PossiblyInvalidArgument`, although the
  array arm is a valid `Countable`. Expectations were not widened in either
  case.
- **Reclassified, not relaxed (2 cases):** Psalm `7.27.0` separates
  `ArgumentTypeCoercion` from `InvalidArgument` at the two sites of
  `assignability/callable-not-closure` and reports
  `generics/template-inference-from-argument` as `InvalidArgument` instead of
  `InvalidScalarArgument`; both renames keep the same line and message, and the
  forbidden controls were moved to the same codes.
- **Fixed on Mago `1.63.2` vs `1.62.0` (0 cases, 0 regressions):**
  no case changed verdict. Every case produced the same diagnostics on both
  versions, so 1.63.2 neither closes nor opens a defect here. 1.63.0 renames the
  docblock-only codes (`impossible-*` and `redundant-*` become
  `docblock-type-contradiction` and `redundant-condition-given-docblock-type`);
  no case in this corpus triggers those codes.
- **Still open on `1.63.2` (31 judged Mago defects):**
  - **False positives (17):** `arrays/catalog-phpstan-3df530270084e3d904a0`, `assignability/catalog-phpstan-abc5fa1b77dc14531ca8`, `callables/catalog-phpstan-554b2c43131257c0d354`, `callables/catalog-phpstan-6931357e80bcf4ac18ca`, `callables/catalog-phpstan-71ff2ec3ba7e1627cfa7`, `enums/try-from-result-nullability`, `generics/catalog-phpstan-28d71ec402e5aaedb00e`, `legacy-patterns/catalog-mago-af46b0f735b875e1a546`, `legacy-patterns/catalog-psalm-6c129980869ba963c7aa`, `legacy-patterns/out-parameter-undefined-variable`, `narrowing/catalog-phpstan-13d11cb24c0ac0aec4c0`, `narrowing/catalog-phpstan-2a3506b6815e78d94aa5`, `narrowing/catalog-psalm-de14e6754f8edfa65da8`, `nullability/catalog-phpstan-3df7186a1b833d024d52`, `nullability/catalog-phpstan-5d813bb8b104d0c619ca`, `nullability/catalog-phpstan-d1f39552939e65fa35c3`, `nullability/catalog-phpstan-f1455a36807cc2badc75`.
  - **False negatives (13):** `arrays/catalog-psalm-13be39b2d9591fa1a9e5`, `arrays/catalog-psalm-59b1c78bfa12967fb1ac`, `assignability/catalog-psalm-2ed1be42908ccc536dd5`, `assignability/static-private-property-access`, `dead-code/catch-never-thrown-in-union`, `dead-code/unreachable-after-exhaustive-elseif`, `generics/trait-generic-base-class-argument-type`, `nullability/catalog-psalm-c517a982a06f57ea084b`, `phpdoc-extensions/catalog-mago-d86bc7b7eabe71006e0c`, `phpdoc-extensions/catalog-psalm-2d4ae8911311e23b45da`, `phpdoc-extensions/catalog-psalm-7a3fdc7ca8bd3d5091c3`, `phpdoc-extensions/catalog-psalm-a02980c52843949bdecb`, `phpdoc-extensions/param-tag-missing-variable`.
  - **Mixed (1):** `narrowing/catalog-psalm-cd294fcb8e014ab18e3e`.
- **Excluded on `1.63.2` (4 cases):**
  - **By-design divergences (3):** `dead-code/catch-never-thrown`, `narrowing/negated-instanceof-unrelated-class`, `narrowing/redundant-instanceof-on-declared-class`.
  - **Skipped on native PHP 8.5.12 (1):** `nullability/catalog-phpstan-0f19731e70a569c020bd`.

Earlier snapshots (such as the
[2026-12-04 Mago 1.63.2 comparison snapshot](results/comparisons/2026-12-04-mago-1.63.2/index.html),
the
[2026-11-30 Mago 1.62.0 comparison snapshot](results/comparisons/2026-11-30-mago-1.62.0/index.html)
and the
[2026-10-18 expanded review snapshot](results/comparisons/2026-10-18-expanded-review/index.html))
remain available for audit, including classifications corrected after additional
source or configuration evidence. GitHub Actions runs also produce downloadable
offline reports.

GitHub Pages rebuilds the 2026-12-04 PHPStan 2.4.0 and Psalm 7.27.0 reviewed snapshot with the current report template.
It deploys only the generated HTML, not the repository, runtime artifacts or
internal state. New measurements need review before replacing that snapshot.

## What a result means

Four judgements enter the agreement denominator:

* **false negative** - the case requires a diagnostic and the analyzer is silent.
* **false positive** - the analyzer reports something the case forbids or that
  the case author did not acknowledge.
* **ok** - the analyzer did what the case requires.
* **mixed** - the analyzer both missed a required diagnostic and reported an
  unjustified diagnostic in the same case.

Two things are deliberately *not* counted:

* **by-design divergences.** Mago's maintainer has stated for several legacy
  patterns that he understands why PHPStan supports them and does not want them
  in Mago. Such an expectation is recorded as `unsupported` with a citation and
  appears in the matrix as `n/a`. PHPStan-specific `@phpstan-*` and Psalm-specific
  `@psalm-*` extensions are handled the same way.
* **tool errors, case errors, and skips.** Crashes and timeouts are failed
  measurements, invalid fixtures are case errors, and incompatible PHP versions
  are skipped. None enters the agreement denominator. Tool and case errors make
  the run command fail, so CI cannot treat them as a valid run.

The report always prints the denominator next to the rate, and lists every
divergence with its citation. A single aggregate number would hide exactly the
information the maintainer needs.

## Why a case is trustworthy

Each case declares where its ground truth comes from (`ground_truth.basis`):

| basis | meaning |
| --- | --- |
| `runtime_proof` | the case ships `runtime/check.php`; the fixture is executed and its real behaviour decides |
| `php_semantics` | the language reference decides, with a stated argument |
| `upstream_test` | taken from the analyzer's own test-suite expectation |
| `upstream_docs` | documented behaviour of the tool, with a citation |
| `maintainer_statement` | a maintainer said so, with a link |

`python3 harness/bench.py validate` rejects a case whose basis is a citation
without a citation, or a keyword without a statement. A case that cannot be
justified does not enter the corpus, because a benchmark is only as good as the
disagreements it refuses to make.

## For analyzer maintainers

The report is a starting point for discussion. Everything needed to check a
finding is in the repository:

```
python3 harness/bench.py gaps --tool mago      # everything mago got wrong, with evidence
python3 harness/bench.py run --case narrowing/is-int-on-string --tool mago
```

Every case directory is self-contained: `composer.json`, fixtures, and a
`case.json` that states the ground truth and where it comes from. The raw output
of every analyzer for every case is written to `results/runs/<run>/raw/<case>/`
during a run, so "the tool did not say that" can be checked instead of argued.

If a case's baseline is wrong or outside a tool's intended scope, contribute a
counterexample, citation or alternative configuration. A semantic fact and a
desirable diagnostic policy are separate questions. Nothing here is automatically
sent to an upstream maintainer.

## Layout

```
cases/<domain>/<slug>/     fixture + case.json + composer.json
harness/                   runner, adapters, classification, reporting
tools/versions.json        the pinned analyzer versions of the last run
results/runs/<run>/        SUMMARY.md, MATRIX.md, GAPS-<tool>.md, report.json
                           (the newest runs are committed; raw output is transient)
docs/                      methodology, case contract, classification rules
factory/                   the autonomous loop that grows the corpus
```

The newest committed run is the baseline the nightly drift job compares against;
nothing depends on a mutable "latest" pointer that two writers could fight over.

## Honest limitations

* Cases are deliberately small. A fixture proves that a rule fires or does not
  fire for one pattern; it does not prove how often the pattern occurs in a real
  codebase, and it does not measure precision over a corpus.
* The corpus is not balanced. It starts from real defects found in a ~10 year
  old, multi-million line legacy codebase, so "narrowing" and "legacy pattern"
  domains are over-represented relative to, say, generics.
* PHPStan is run at level 9 and Psalm at errorLevel 1 for every case. Analyzer
  levels are part of the expectation, not an accident: a case that is only
  expected to fire at a lower level says so in `config`.
* Runtime proofs are samples, not proofs. `runtime/check.php` demonstrates the
  behaviour for the values it tries; the exhaustive argument is the language
  reference quoted in the same case.

## Relation to the speed benchmark

`alfredbez/php-toolchain-benchmarks` (a fork of `carthage-software/php-toolchain-benchmarks`)
measures speed. This repository compares behavior against explicit baselines.
Neither substitutes for evaluating the tools on your own project.

## Contributing

External contributions are welcome: new reproducers, corrected expectations,
source citations, configuration comparisons and report improvements. Small,
independently runnable cases are easiest to discuss. Add cases under `cases/`,
explain the expected behavior, cite the evidence and run `validate` plus the case.
When proposing a different expectation, explain the semantic or policy reason;
a disagreement with this benchmark is not automatically a defect in the tool.

## License

MIT.
