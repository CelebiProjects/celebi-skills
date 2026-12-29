# Parallel development and consolidation

Agree on the common input versions, fixed assumptions, comparison metrics,
resource budget and permitted changes from the user's goal. Inspect links,
destination names and baseline results first. Keep external inputs stable
and read-only. An input symlink does not prevent writes.

## Prepare independent work

From the common Project or Directory use relative paths and fresh destinations.
An existing destination directory can cause nesting. Use Celebi object commands,
never filesystem copies of managed objects. Have one coordinator serialize
copies and shared graph or snapshot changes. Copying can impress the source.

- Parameter changes only? Copy the Task and share the Algorithm.
- Changing reusable code? Copy the smallest Directory containing the Task
  and Algorithm. If separate, copy both and relink the copied Task with
  `celebi-cli add-algorithm` from that Task. Check inline overrides.
- Multiple stages? Copy their common subtree. Verify internal predecessors
  point inside the copy and external aliases still refer to the baseline.
  Keep large upstream datasets outside the copied tree.

Example from the parent of Base, which contains Model and Fit:

```bash
celebi-cli cp Base DevA
celebi-cli cp Base DevB
```

Inspect each copy with ls and predecessors. Give each copy's README a
specific question, fixed inputs, allowed variation and evidence to return.
When parallel agents are requested and available, pass the README text or
instruct each worker to read the scoped READMEs before implementing:

> Develop DevA according to DevA/README.md and the relevant parent and
> object READMEs. Edit only DevA. Report proposed shared changes to the
> coordinator. Return results, run and impression IDs, plots, limitations
> and unresolved decisions. Leave renaming and deletion to the coordinator.

Otherwise run the same scoped studies yourself. Parallelize disjoint edits
and independent jobs within available resources. Coordinate submissions
and avoid racing shared state. Verify each run used the intended inputs.

## Decide and tidy

Compare with the baseline under matched conditions. Flag confounding changes
or interactions. Present a short keep/rename/discard proposal with evidence,
downstream consumers and any decisions needed. Let the analyst select the
method and deletion scope. Honor explicit choices already made. Choosing a
winner alone does not authorize deleting alternatives.

Preserve consequential evidence and rationale in the surviving README before
discarding work. Ensure referenced plots and numbers remain accessible.
For example, if DevA is selected, Nominal is free and DevB is explicitly
approved for deletion, first run `celebi-cli mv DevA Nominal`. Verify links
and impression IDs after the move, before further edits. Consumers follow
the moved object. Reusing an old name does not redirect its previous consumers.
If Nominal already exists, agree on a distinct name for the old object,
move it first and verify its consumers before reusing the name. Redirect
consumers only when the intended switch is clear and authorized. Revalidate
changed calculations and affected descendants.

Check successors of every object in the discard subtree and outstanding runs.
Resolve any surviving dependencies first. Only then run `celebi-cli rm DevB`
from the parent and verify the remaining graph. Leave undecided copies intact.
Object deletion does not authorize purging remote data or caches.
