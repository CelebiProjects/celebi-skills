---
name: celebi-code-quality
description: Check Celebi Analysis Repository hygiene and reproducibility when writing or reviewing Task and Algorithm code, including random seeds, runtime paths, impression references and files outside managed objects.
---

# Celebi analysis code quality

Apply these rules during development, production, repairs and review. Apply
them to every language, notebook, wrapper and executable configuration,
including generated commands. Keep the checks outside the analysis tree.

## Reproducible randomness

Every stochastic operation must use an explicitly seeded generator or a
documented deterministic stream. Include simulation, sampling, shuffling,
splits, minimizer initialization and library-internal RNGs. Set each relevant
backend's seed before use. Avoid entropy, wall time, process IDs, Python's
salted hash and seed values that select entropy (e.g. ROOT TRandom3 seed 0).
Prefer a Task parameter passed through the command. Record the base seed
and derivation in the existing README or output. Derive independent streams
from stable identifiers such as the subtask index, never scheduling order.
Use common streams across variants only for intentional paired comparisons.

Example inside a repeated Task's Python calculation, with integer arguments
from `--seed "${seed}" --index "${index}"`:

```python
rng = np.random.default_rng(np.random.SeedSequence([args.seed, args.index]))
sample = rng.normal(size=1000)
```

Check that repeating the same inputs and seed reproduces results within
stated tolerance and that independent indices do not reuse a stream.

## Portable inputs and outputs

Do not reference an impression directly in analysis code, command templates
or parameters, even indirectly by constructing a cache path or injecting an
ID. Declare the upstream Task and read through its input alias, e.g.
`events/stageout/events.root`. Keep IDs in provenance and review evidence.
No absolute file paths, home expansion, machine-specific mounts or traversal
into sibling workspaces. Do not hide absolute paths in environment variables
or parameters. Use runtime code links where supported, declared inputs and
relative workspace paths. Write retained outputs under `stageout/` and leave
upstream data untouched. Register external data through Celebi. Registration
locations, managed metadata and service administration are separate from
analysis code.

## Repository layout

Inspect hidden entries as well as the Celebi tree. Project and Directory
levels contain managed children, their own README.md and .celebi metadata.
Respect established infrastructure such as project .celebi-env, version
control files and project .celebi-workaround. Do not treat arbitrary hidden
paths as exceptions. Keep source, tests, configuration and any package
subdirectories inside their owning Algorithm or Task. Keep loose scripts,
plots, caches, notebooks and temporary agent files out of container levels.
Use a temporary directory outside the repository or .celebi-workaround for
local scratch. Never hand-create object metadata. Report existing exceptions
and their impact before proposing moves or deletion.

## Check and report

Run the bundled read-only checker using the actual skill installation path:

```bash
python3 /path/to/celebi-code-quality/scripts/check.py PROJECT_ROOT
```

Exit 0 means no automated findings, 1 reports findings for review, 2 indicates
an invalid root or failed scan. Inspect findings in context. The script checks
container layout, common Python RNG patterns and selected path/ID patterns
in source and YAML. It cannot establish runtime values, RNG control flow,
library defaults or complete coverage of languages. Manually check these,
including notebook cells and indirect paths. If a check is unavailable, say
so. Fix in-scope violations and recheck. Report pre-existing unrelated
findings separately. Do not claim production readiness with unresolved
violations in the calculation.
