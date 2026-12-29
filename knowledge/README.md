# Learning across features

One correction can help the next feature without turning a local choice into a rule for every project.

| Scope | Where it belongs | Example |
| --- | --- | --- |
| One decision | Feature document in the target project | Offer manual refresh on this screen. |
| Project convention | Project instructions | Use this repository’s standard refresh control. |
| General preference | Private rules in this checkout | When proposing background sync, compare manual refresh and explain the risk of stale data. |

## From observation to rule

1. Capture corrections, rework, missed checks and avoidable effort during the feature. Before acceptance, offer the original `$retro` command with the actual feature and session. Wait for explicit invocation. If there is no lesson, skip the entry.
2. Keep private examples, identifiers, and source links in the project. For a reusable lesson, write an anonymized candidate to `knowledge/inbox.md`. Include the context, consequence, scope, trigger, proposed action, exception, decision and a way to measure the effect. Merge duplicates by scope, trigger and action.
3. Ask the owner to accept, narrow, defer or reject each proposal. A direct standing instruction applies immediately within its stated scope. Silence and repetition grant no permission. Prefer a deterministic check where feasible.
4. Keep only accepted general rules in `knowledge/rules.md`. Create these files on first use. Give leads and reviewers only the active rules that apply to their assignment. If a transfer fails, mark it pending in the project, check for a previous write, and verify the result before clearing the marker.
5. On the next relevant feature, compare the outcome with the added effort. Propose narrowing or retiring a rule if it no longer helps.

The two local files are ignored by Git by default. Store any shared history in a private, authorized location. See the [acceptance procedure](../skills/feature/references/learning.md).
