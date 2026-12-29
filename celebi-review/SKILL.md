---
name: celebi-review
description: Review a Celebi calculation against its README, independently reproduce a specified computation, or audit a result against the analysis design across the DAG. Use for scientific analysis checks beyond inspecting job output.
---

# Review a Celebi analysis

Identify the claim or calculation, version, inputs and requested review scope.
Use the corresponding approved READMEs, including relevant parents. Report
missing specifications or differences from the current working tree. Never
edit the reference to match observed behavior. Use celebi-impression-management
for provenance and celebi-output-checker for run evidence. Distinguish a
snapshot from an execution, including when the same snapshot ran twice.

Use celebi-code-quality for the applicable version. Check deterministic
seeding, direct impression references, absolute paths and unmanaged files.
Separate current checkout findings from claims about historical runs.

## Q1. Does the calculation implement the specification?

Derive expected behavior from the Algorithm and Task descriptions. Pick
checks that could reveal consequential errors. For a fit, check the specified
line shape, normalization over the actual range and boundary behavior.
For weights, compare per candidate using identifiers and check sums.
State tolerances and compare intermediate quantities to find the first
disagreement. Distinguish code defects from ambiguities for the analyst.

For independent implementation, prepare a clean session or isolated worker
before inspecting original code or results in that context. Supply only
the specification, necessary inputs and environment information. Exclude
original source, outputs, development dialogue and README sections revealing
answers. Freeze the independent implementation and predictions before
comparison. If isolation is unavailable, label the check as non-independent
and explain what was compared.

## Q2. Does the workflow implement the design?

Start at the reported result and trace actual upstream versions. Compare
Project and Directory intent with predecessor links, aliases, effective
commands, logs and consumed artifacts. Verify selections, units, shared
definitions and candidate identities across boundaries. A declared edge
alone cannot establish which file was read. For a changed fit range, check
that the spectrum uses the new weights even for candidates common to both
fits. Revisit affected descendants and retain applicable unaffected checks.

## Q3. What still requires scientific judgment?

Explain which assumptions remain untested even if Q1 and Q2 agree. For
example, matching weights cannot establish an unbiased spectrum. Show
correlation studies or closure tests if available and label missing evidence.
Provide the relevant plots, numbers, discrepancies and uncertainties for
personal inspection. Scientific acceptance belongs to the analyst and
publication review to the collaboration. Never infer either from a run.

Report in conversation by default. Link each finding to the object,
impression, workflow/run and evidence where available. Identify checks
performed, skipped or inconclusive and decisions pending. Do not create
a mandatory REVIEW.md or change the reviewed snapshot to store findings.
