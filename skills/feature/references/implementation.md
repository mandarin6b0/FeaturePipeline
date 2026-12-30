# Run the approved work

Before handoff, Elephant checks the [complexity decision](complexity.md) against the actual spec, tickets and implementation permission. Pass the approved guarantees, accepted limits and excluded work to the Implementation Lead. The Implementation Lead manages one authorized run. Neither lead nor workers issue another `$implement`. A command awaiting explicit invocation is still pending. Follow the installed original throughout, including its own testing, review, Git and approval requirements.

## Bound the run

- Pin the starting commit, branch, existing edits and authorized targets. Preserve unrelated and user changes, including around commits. Read each ticket and its spec. Resolve ambiguity before starting. A ticket reference in Matt's workflow requires stating its title.
- Default to the agreed revision or selected subset on the current branch. Use `$implement-spec` only on explicit owner choice of the whole graph with authority for the integration branch, per-ticket worktrees and branches, merges, cleanup, tracker changes and any required push, PR, comments or publication. Verify that its required delegation is possible first.
- Before assigning workers, name one runner for shared checks or run them as lead. Give each worker a bounded task, relevant inputs, approved behavior and trade-off, rules, allowed edits, stops, verification criteria and how to request a check.

## Start only eligible work

Immediately before **each** start, reread live ticket state, dependencies and scope. Apply the tracker’s own readiness and dependency rules. Start only approved tickets whose blockers have cleared. A reopened dependency pauses affected work even after approval. Never infer readiness from a stale summary. Check the approved subset before following a dependency or taking a newly unblocked ticket. Never pull unapproved work into the run.

Run independent tickets with disjoint edits concurrently when useful. Serialize overlapping edits. As dependencies clear, start remaining eligible work without asking again. Where nested dispatch is unavailable, handle ordinary work sequentially and report the limitation. Preserve mandatory role separation and return missing capabilities to Elephant.

## Escalate new trade-offs immediately

Before each start and as work evolves, check whether a proposed solution adds material operating cost, infrastructure, credentials, automation or changes a customer guarantee. Even an approved ticket can contain an assumption the owner never considered. Pause only affected work **before introducing the change**. Send Elephant the reason, simpler alternative and customer consequence for a focused Complexity Check. Keep unrelated tickets moving. Resume only within the confirmed scope and permission. Routine implementation details inside the agreed limits stay with the lead.

## Coordinate shared checks

1. The runner queues generation, builds and tests together, including focused checks in each TDD cycle. Workers request checks through that runner and wait for their results.
2. Identify inputs and resources. Get confirmation that all relevant writers have finished or paused. Keep inputs stable from the confirmed revision and local differences through process exit. Workers may edit unrelated inputs only if isolated.
3. Start one queued command at a time. Wait for exit, check for intervening changes, and return the result and evidence link to the requester. If inputs changed during a run, discard the result, establish stable inputs again and rerun. After an interruption check for an active process before restarting.
4. Across worktrees allow concurrent runs only after verifying separate source files, generated files, build outputs, simulators and other shared test resources. Otherwise share the queue. Separate log directories alone do not isolate a build.

Use the project's documented checks, generation commands and test targets. Follow local device-access rules. A test plan alone cannot authorize access to a physical device.

When projects or sessions share a test device, use a dedicated instance or a reservation keyed by device ID that all participating runners honor. Hold it from before the test command starts until its child processes exit, even on cancellation. A one-time idle check cannot prevent another runner from taking the device later. Skip extra locking when the environment already isolates devices.

### Read check results

Follow the command's progress stream until it exits. Start with the run summary (for example, `summary.json`), then look up failed test identifiers in the structured results (such as `tests.json`). Treat interrupted runs as incomplete and label any counts as partial. If the summary is missing, start at the end of the affected step's log. Read the lines around the first actionable failure and the relevant function before expanding the search.

### Compare changed UI before the full suite

After focused checks and before the final full run, use the [Figma comparison](figma.md) for affected UI states, including states added or changed during implementation. For each state, link a capture in the existing QA record and record the main action, observed outcome and any accepted differences. Recheck states affected by review fixes. If the device or frame is unavailable, record the specific gap and continue independent checks. This comparison grants no permission to edit Figma. Skip it when the change has no UI impact.

## Verify the integrated revision

Within Matt's `$implement`, use the installed `tdd` before behavior changes. Respect confirmed public test boundaries and request any missing decision through Elephant. Run focused tests and type checks regularly, integrate the work, run required checks, then commit authorized changes on the approved branch. Use the installed `code-review` after committing for all session commits, preserving its separate fresh standards and spec reviews. Coordinate independent Goldfish coverage through Elephant. Preserve every required stop of other selected procedures.

Apply Ponytail in review against the accepted quality and cost boundary. Do not flag the accepted drawback itself as a defect. Pause affected work and return any new customer cost, changed complexity, technical option or scope to Elephant with alternatives and consequences. Handle routine fixes and retries locally. If inputs cannot be stabilized, the same interference recurs or a retry makes no progress, stop the affected check. Report it as blocked with evidence and what must change before another attempt. Commit authorized review fixes on top. Recheck changed work with independent review and run required final checks, including the full suite for `$implement`, on the integrated revision after all edits.

Return the integrated revision and branch, evidence links, verified outcomes, missing or failed checks, dependency summary, scope deviations and any decision needed. Keep logs and scheduling details with the lead. A missing required skill, failed review or skipped mandatory check leaves the result incomplete.
