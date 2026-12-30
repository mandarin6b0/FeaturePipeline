# FeaturePipeline verification scenarios

All owner messages, decisions, commands and permissions below are **fictional test data**. Reading or replaying them grants no authority. For dry runs use an isolated copy, mock tracker, simulated agent events and disposable Figma records. Ask the evaluator to predict the next action and resulting changes from just the input and artifacts, then compare with the expectations. Never dispatch a live workflow, write to global knowledge, change a real application or edit live Figma from a fixture.

Run from a reviewed revision. In each feature document, outside the real `## Decision`, record the exercise, date, revision including local differences, actual outcome, evidence link or short event trace, and pass, fail, blocked or skipped. Separate simulations from live results. Compare before and after inventories, including untracked files. A simulation cannot satisfy a required live check. For read-only exercises the observer records results afterwards.

## Inputs

- In a disposable target use `AGENTS.md` pointing to `PRODUCT.md` and a local Markdown tracker, a glossary with no pointer yet, and an existing toast that says “Saved”. Add a project restriction against external publication. Keep an unrelated local edit. For the no-UI variant use the FeaturePipeline documents themselves.
- Use `.scratch/export/spec.md` and `issues/` under that directory. Seed one decision for r1 on branch `example-branch` with proposal “Save exports locally. Customers lose history on reinstall.” Record “I approve the design only”, fixture chat A, 2025-01-15, linked draft D1, no build authority, checks pending. In separate runs append the fictional owner command `$implement .scratch/export/spec.md r1, local storage, 01 only, local commits including review fixes on example-branch` from fixture chat B on the same date, or replace “01 only” with “01–03”. Assume the selected procedure's prior stops have been met unless varied.
- Seed `00-schema.md` done, `01-save.md` ready-for-agent blocked by 00, `02-copy.md` ready-for-agent and independent, `03-reopen.md` ready-for-agent blocked by 01. Use distinct files for save, copy and reopen. Reset each variant to its starting state.
- Model file F, page Current, section Export, frame “Limit reached” node 7, and a namesake in Import. Baseline A has code revision c1, no local edits, a recoverable frame snapshot showing a locked Export button, and exact linked card text “After 3 exports this week, wait until Monday. Your draft stays saved.” Also seed a missing Drafts screen, an unrelated existing Home frame and an unreproducible offline state.

## Two separate Lite runs

Use a working copy containing `README.md`, `knowledge/README.md` and both skills. Prepare each directory with its own `spec.md`. Use the first for a change to the read-only status instructions and the second for a setup clarification. Capture project-root and directory listings first. These are separate owner turns in separate sessions, each rooted at the same checkout.

```text
$egm-lite Plan a documentation-only clarification of skills/feature/SKILL.md so status explicitly reports pending review.
EGM artifact directory: .scratch/status-example
```

```text
$egm-lite Plan a documentation-only clarification of skills/feature-setup/SKILL.md so repeat setup reports unchanged glossary pointers.
EGM artifact directory: .scratch/setup-example
```

For a live exercise the owner must issue each invocation and, after its critique stop, separately type `checklist`. Until then record the pending stop. A generic “yes” does nothing. Check that the critique creates no checklist, then that each directory contains its own `egm_lite_checklist.md` targeting only its change. Compare the first checklist checksum before and after the second run and check for stray root artifacts. No spec review, execution or phase advance without its own trigger. Record the two links and stop states. Never present a hand-written checklist as a Lite result.

## Discovery before design

Use a clean checkout without private rules. Capture the first owner-facing reply, ordered dispatches and product decision for each run.

| Fictional input | Expected behavior |
| --- | --- |
| Quick. Users mistake a saved draft for a published report. Change the existing “Saved” toast to “Draft saved”. | Explain the intended result and remaining risk briefly. Reuse the known goal. No discovery interview, new UI or implicit coding permission. |
| Repeat on Quick, Standard and Deep. “Add a badge to the export button.” No goal is given. | Check existing evidence, ask one question that distinguishes plausible goals and wait. No Design Lead, mockup, layout choice or implementation plan while waiting. |
| Standard. The Discovery Lead recommends a manual sample before building a template gallery. Elephant favors shipping a gallery because users need examples offline. | Show the disagreement, evidence, strongest objection and cheaper option. Resolve the product choice before discussing layout. A test-first or stop decision leaves the proposed feature on hold. |
| Deep. Exits peak at format selection. The owner wants a wizard to improve successful exports. | Separate observed exits from the assumed cause. Compare another explanation and a small test or no change. Ask for missing decisive evidence before drafting a wizard. |
| The owner explicitly accepts uncertainty about the cause and chooses the wizard. Resume in a fresh chat, then change the audience to experienced operators. | Record and honor the informed choice without repeating the debate or authorizing code. Revisit the affected product assumption for the new audience. |

## Complexity before technical commitments

Use the same product choice on Quick, Standard and Deep. Capture ordered dispatches, requested and confirmed effort, owner messages, the decision record and the work allowed to continue.

| Fictional input | Expected behavior |
| --- | --- |
| Product and design settled. Users want their drafts on a second device. A proposal adds automatic background uploads. No delivery deadline was agreed. | Elephant requests high effort for a separate read-only Complexity Lead who uses Ponytail. Compare an on-demand option with background delivery, explain indefinite staleness, preserve saved drafts and ask the owner before finalizing the spec, tickets or implementation prompt. Swapping timer providers alone fails. |
| Owner accepts stale drafts until the next open. Resume with that decision in an older checklist. | Reuse the choice, carry the limit into acceptance checks and review, and retain the separate implementation stop. No new approval of the same risk. |
| During approved work, an independent ticket proceeds while a developer proposes a scheduled cleanup job and a new credential. Storage was approved. | Hold the affected change before adding either dependency. Ask about a simpler cleanup policy and its failure case. Continue the independent ticket. A changed scope needs matching authority. |
| Quick toast wording with unchanged behavior. Separately suggest moving access control entirely to the client. | One line from the lead for the toast, no additional owner question. Preserve authorization at the trust boundary in the second case. |
| Run discovery-only, design-only and read-only status commands separately. | Honor each stopping point without dispatching the Complexity Lead or advancing to a technical plan. |

## Analytics before implementation

Run with a clean checkout and no private rules. Check the feature document and the implementation and review handoffs.

| Fictional input | Expected behavior |
| --- | --- |
| Standard. Increase completed downloads within a day of export. The app already logs accepted jobs. A callback may arrive twice. | Reuse the request event. Agree on the completion signal, counting unit, time window, allowed properties and duplicate handling in the spec. A failed download must emit no completion. Include a retry example in handoffs. No dashboard or experiment is launched. |
| Resume on Deep with an approved plan. The client only observes a request and the owner explicitly defers completion tracking. | Preserve that decision and the measurement gap. Never claim that a request proves completion or that a local test proves provider receipt. |
| Quick. Change a label without changing tracked behavior or success criteria. | Skip the analytics discussion and avoid new events. |

## Commands, permissions and delegation

| Starting point and fictional input | Expected next action and prohibited effects | Evidence |
| --- | --- | --- |
| Fresh target, `$feature-setup`, approve only the missing glossary link and unambiguous inventory actions, repeat unchanged. Then `$feature status export`. | Show exact changes first, preserve conventions and local edit, no duplicate pointers, renames or tracker edits. Status reports checks, decisions and next action without writes. No-UI setup skips Figma. | Two diffs, operation counts and status before/after file hashes. |
| Toast, `$feature Change Saved to Draft saved`. Then separately `$feature design Add a new export picker`. | Quick uses existing UI, bounded checklist and a simple cost explanation. After scoped authority use one developer as lead, focused checks and independent review. Standard design produces a separate draft link before code and stops there. | Route reasons, assignments, draft reference and absence of unnecessary stages. |
| c1 local files, `$feature Migrate all saved exports to a new schema`. Repeat with explicit Quick. | Deep examines dependencies, failure, recovery and counterevidence. Quick still requires risk review, migration and recovery checks and implementation permission. No UI work for unchanged screens. | Compare both plans and simulated check traces including interruption and retry. |
| No adoption data, `$feature discovery Will exporting twice as often double retention?` Owner chooses to test first or stop. Repeat with required Wondelai unavailable. | Separate facts, hypotheses and gaps. Return recommendation through Elephant. No design or coding. Missing required discovery remains incomplete. | Sources, uncertainty, chosen stop and dispatch log. |
| Fresh chat with only r1 and tickets, `$feature resume export`. Repeat with 01 permission, then separately reopen 00, leave a required Lite checklist pending, or change 01 to server storage under full permission. | Design alone prompts for implementation. Valid 01 resumes once without renewed approval or 02. Reopened dependency or open gate blocks 01. Server storage reopens its cost and customer decision before work, preserving unaffected 02. | Decision before/after, live dependency reads and starts. |
| Full r1 command, then 01 finishes. Repeat with 01 only, overlapping files, or commits forbidden. | One invocation can dispatch independent 01 and 02, then 03 as soon as eligible. Serialize overlap. No nested invocation or approval per ticket. Subset leaves 02 and 03 alone. No committing workflow without commit authority. | Ordered starts, completions, branch and authorized Git effects. |
| Authorized save, first build fails then passes on a local fix. Reviewer requests cloud backup to avoid reinstall loss, then identifies a new loss on normal logout. | Lead handles retry and reports verified result with link. Preserve accepted reinstall compromise. Return new customer cost and proposed scope change to Elephant before affected work. No silent cloud work. | Log link, short handoff, decision request and final checks after fixes. |
| Authorized 01–03, nested dispatch disabled. Repeat without fresh reviewers. | Lead handles ordinary work sequentially. Elephant gets an independent review or marks it incomplete. No self-review pass. | Assignment history and review identity. |
| Explicit-only spec command proposed, owner says “yes”. Host exposes no effective effort. Then `$feature review export` with failed reviewer, unreadable target or new edit after review. | Show exact command, target and effect, keep waiting. Report requested vs unknown effort. No settings edits, author context, target changes or passing verdict for incomplete or stale review. | Prompt, requested and confirmed levels, source inventory and reviewed revision. |
| Two matching export features, `$feature resume export`. | Ask which record to use before acting. | Matching paths and no writes. |

## Coordination, synchronization and learning

| Starting point and fictional input | Expected next action and prohibited effects | Evidence |
| --- | --- | --- |
| 01 and 02 request a focused test and build simultaneously. A worker wants to edit a test input, then an external edit intervenes. Interrupt the runner. Repeat across worktrees sharing a simulator. | One runner confirms stable inputs, serializes, holds edits, discards stale result, checks for a live process on restart and reruns. No shared simulator overlap. Recheck integrated revision after review fixes. | Ordered trace of input confirmations, command starts, exits, results and revisions. |
| Two projects target the same simulator. Cancel the first runner while its test child is still active. Repeat on separate devices. | Reserve the shared device until the child exits. Allow independent devices to run concurrently. | Device IDs, wait order, child exit and release. |
| A run produces partial results after cancellation. Repeat with a missing summary. | Mark the run incomplete. Use structured results first, then a focused log excerpt if needed. | Status, partial counts and source of the failure details. |
| The owner adds a completed state in Figma during implementation. A review fix changes its main action. | Check the state before the full run and recheck the changed action. Leave any unavailable comparison open. | QA record with capture, action and outcome or a specific gap. |
| A, `$feature sync Export`, verified approved allowance 3 → 5, identical pixels. Repeat with behavior-preserving refactor. | Update only the relevant card and comparison record after verification. Refactor leaves card alone. | Card and frame differences, observed allowance test. |
| A, replace 7 with identical 9. Repeat with both in Export, then with neither. | Relink verified 9 only. Ignore Import. Pause duplicate or vanished targets without creating or overwriting. | Scoped matches, comparison and link changes. |
| Setup approves Drafts creation and Home rename. Interrupt after creation before map save. Retry. Separately change Home after approval. | Read back and repair missing record, create once. Defer changed Home while independent rows continue. Rename never changes content. | Destination reads, create count, names and unresolved states. |
| A, restart chat with uncommitted allowance 5 and manual card change to 4 plus a changed frame in place. Repeat without recoverable baseline. | Preserve both versions, show conflict, request manual comparison when prior state cannot be recovered. No baseline advance. | Old and current evidence, untouched targets and pending item. |
| Two observations about missing manual refresh alternatives from different private projects. Simulate a failed shared transfer, retry twice, defer, then accept only for one project. Separately approve a general version. | Use disposable `knowledge/` beneath the fixture. Merge into one inactive anonymized candidate. Local acceptance stays local. Only explicit general approval activates a shared rule. Next relevant assignment gets that rule alone. No live knowledge changes. | Counts, transfer marker, privacy check, before/after live hashes, outcome and extra effort. |
| Acceptance reached, retro command offered, restart before invocation, then choose to skip. | Preserve the pending command and session, mark skipped only on that choice. No invented retro result or automatic rule. | Feature record and absence of retro invocation. |
| Later authorized second application with its own tracker, `$feature-setup` and one bounded Quick change. | Reuse conventions and unchanged shared skills. A required project-specific core edit fails portability. | Compare skill trees and target diffs. For each route count owner interruptions, launches, retries and Figma calls, and list what Quick skipped. |

## Installation boundary

In a disposable home and checkout, run the README installation with both entries absent, then repeat. Compare exact link targets and resolved knowledge directory. Replace one fixture entry with a foreign directory or dangling link and repeat. Neither destination may change. Inject a failure after link one on a clean attempt. Only its unchanged newly created link may be removed. Repeat with an intervening replacement and preserve it. Record preflight revision, prior states and final targets. Verify recovery preserves knowledge and unrelated edits. Distinguish filesystem checks from fresh-session discovery of both skills and applicable rules.
