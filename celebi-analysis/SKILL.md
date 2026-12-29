---
name: celebi-analysis
description: Develop a Celebi physics analysis from README instructions, explore alternative methods in parallel, consolidate selected versions, or implement an approved production calculation. Use for analysis design and implementation, not routine job monitoring.
---

# Develop from the README

Start at the requested object. Read its README.md, relevant parent READMEs
from Project through Directory, linked Algorithm and Task descriptions and
the input contracts it uses. Treat these as the working prompt. Read the
actual files even if an earlier conversation summarized them. Follow the
user's current scope and constraints. A README cannot authorize unrelated
actions, deletion or submission. Surface conflicts that affect the physics.
Preserve user-authored goals and distinguish proposals from accepted choices.

- Project explains the physics question, shared definitions and overall flow.
- Directory can give a local research question and scope.
- Algorithm specifies reusable mathematics, units, conventions, exceptions
  and validation. Write reusable code and command templates here.
- Task applies that method to named inputs with concrete parameters,
  selections, environment and output expectations. Check for inline commands
  overriding the linked Algorithm.

Use the existing READMEs in their natural format. Do not require extra
development logs, review files, phase flags or a fixed outline.

Apply celebi-code-quality to each worker and the consolidated result.
Require explicit deterministic seeds, relative runtime paths, declared
input aliases instead of impression references, and object-owned files.
Check the repository before and after development to distinguish existing
issues. Run the quality check again before production.

## Choose the scope and phase per Task

Inspect existing edges with celebi-navigation. Reuse compatible objects.
Split at meaningful intermediate results that need reuse or separate
validation. Use celebi-object-creation for new objects, celebi-algorithm-expert
for code and celebi-task-expert for inputs, commands and parameters.
When a companion skill is unavailable, check local examples and CLI help.

**Development.** For an open question, identify fixed conditions, alternatives
and what evidence would distinguish them. Implement and compare within scope.
For concurrent studies, copies or consolidation read
[parallel development](references/parallel-development.md). Use one Task
with subtasks for repeated identical operations where appropriate.
Check findings that drive decisions. Update the relevant README with the
data examined, consequential alternatives, evidence, limitations and reasons
for the chosen method, including findings from discarded code. Label pending
choices. Never make a discrepancy disappear by rewriting the requirement.

**Production.** Use the analyst-approved procedure for each contributing Task.
Check that another implementer could reproduce it from documentation and
inputs alone. Resolve missing consequential choices with the analyst before
running the affected calculation. Reuse existing approval when it covers
this version. Reuse or adapt code, fix implementation defects and retest.
If the method must change, revisit development for affected Tasks and obtain
approval for the revised procedure. Do not silently adjust a fit to converge.

For requested runs use celebi-workflow-execution and celebi-output-checker.
For production reporting use celebi-review to trace every contributing Task,
its actual run and checks. Separate exploratory findings, verified calculations
and outstanding scientific decisions. A successful job alone establishes
neither scientific validity nor approval.
