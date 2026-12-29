---
name: feature-setup
description: Prepare a project for FeaturePipeline or reconcile an earlier setup. Use for project onboarding, checking missing references, or planning the first Figma inventory before feature work.
---

# Prepare a project

Act as Elephant, the owner's single contact. Use the owner's language. Setup prepares references and the product map. It grants no authority to implement, publish or reconfigure the host.

## Inspect before proposing edits

1. Identify the target root and read applicable local instructions first. Check branch, revision, existing changes, repository restrictions and actual access to documents and tools. Keep a before-state for the target and both shared skill directories. Respect local edits.
2. Resolve **this** installed `SKILL.md` with `realpath`. From its real containing directory go up two levels to the FeaturePipeline checkout. Read `knowledge/README.md` there and applicable active rules in `knowledge/rules.md` if present. Pass only those rules to the relevant leads and reviewers. An absent rules file is normal. Report an inaccessible source. Never fall back to the target project's similarly named directory.
3. Follow existing pointers to the product brief, glossary, architecture decisions, design sources, feature documents and tracker. Determine actual paths, statuses, dependency and closure rules, test and generation commands, allowed devices and Git restrictions. Check whether existing pointers still resolve. A local tracker stays local.
4. Inspect the installed originals and their invocation policies. Check the individual Wondelai product-strategy skills listed in [the feature workflow](../feature/SKILL.md#choose-what-to-do) and Matt's research for evidence work, Ponytail for trade-offs, design tools and Figma for UI, and the selected EGM, Matt implementation, testing, review and retro workflows. Distinguish installation, invocation rights, readable resources and permitted writes. Check fresh review and nested delegation separately. Request `high` for Elephant, `medium` for bounded inventory and `high` for risky decisions and independent review. Report requested and host-confirmed levels separately, including unknowns or mismatches. Leave settings untouched. Report missing capabilities against the affected steps. Skip Figma entirely on a project without UI.

## Present the proposed changes

List exact target paths with existing and proposed references, and any tracker and external effects. Prefer adding missing links in existing instructions. Preserve conventions and unrelated text. Reconcile existing entries in place on repeat visits. If all references and any UI inventory match after inspection, report no changes and finish.

For UI work, assign one Design Lead under [the feature coordination rules](../feature/SKILL.md) and follow [the shared Figma comparison](../feature/references/figma.md) from the real sibling directory. Check access to the intended file without a test write. Present **one full inventory before any Figma write**, including exact destinations, links, names, states, operations, previews, duplicates and gaps. Existing Figma access alone grants no permission. Propose project and Figma changes together where practical. Show the owner a link, a short before → after diagram, the customer effect, relevant MUST, MUST NOT, SHOULD or MAY constraints and one precise approval question. Record what the reply covers in the agreed project record.

If project configuration genuinely needs `$setup-matt-pocock-skills`, preview the actual steering block, tracker and domain files, any renames, remote changes and, when Section B applies, triage mappings, label file and proposed external labels. Give the owner the exact original invocation with target and effects in this chat. Wait for that command and preserve the installed procedure's section questions, draft and confirmation. Never replace a working tracker or infer permission to create external labels.

## Apply and verify

Apply only accepted changes after rechecking for intervening edits. For Figma follow the [first inventory procedure](../feature/references/figma.md#first-inventory), including its verification gate. Reconcile every approved row, leaving blocked or unverified items visible. Compare actual diffs, including new files, and Figma operations to the approved list. Check that the links resolve, statuses and local edits survive, and an unchanged rerun would add or rename nothing. Verify application trials left both shared skill directories unchanged. Report any required project-specific core change as a portability failure.

If the project lacks a design map, propose a location alongside its product documentation. Show current and proposed frame names side by side and identify same-section collisions. Introducing a naming convention still requires approval of the actual inventory.
