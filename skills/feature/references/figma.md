# Reconcile the product map

Use the same comparison during setup, before and after affected work, and for `$feature sync [area]`. Limit the comparison to the requested scope. Without an area, check scenarios affected by changes on **either** side, including uncommitted behavior changes. Never infer “unchanged” from a clean Git diff or matching pixels alone. Read-only commands never authorize repairs.

The Design Lead uses the installed Figma tools within confirmed file access and owner permissions. Keep implemented screens, significant states, reusable components and customer behavior cards on the current map. Keep proposed changes on a distinct draft page. Internal APIs, storage, architecture and rationale stay in the project. Git cannot undo a Figma edit.

## Establish the comparison

Reuse the project's map if it identifies each scenario and can recover its last verified state. Keep the minimum missing evidence alongside it in the project. Keep the following details for each scenario.

- screen, state, relevant code paths, verified revision and relevant local differences
- file, current or draft page, section, exact frame name including state when used, last node link and linked component or card
- retrievable appearance of the frame and exact card or version, verified customer behavior, approved differences, unresolved checks and last verification

A live link cannot prove the previous contents. Prefer retrievable versions, otherwise use a small approved snapshot. If prior evidence is unavailable, request a manual comparison before overwriting an unverifiable item. Retain both versions and leave the last verified comparison in place until resolved.

Write cards for customers in their language. Link the action to the relevant screens and states. Cover when it is available, what the customer does and sees, what changes, where to check it and how to recover. Share one card across related states. For example, “Export → At the weekly limit, tapping Export shows the limit message. Your draft stays saved. Try again on Monday.”

## First inventory

Inventory from the implemented product as well as Figma. Trace navigation and reusable components, check significant states, and identify missing designs, same-section duplicates, naming conventions and unreproducible states. Mark unobserved states unverified. Never infer their appearance as fact.

Before the first write, Elephant presents the **entire inventory** for one owner decision. Each row shows the file, current or draft page, section, link or confirmed gap, current and proposed exact names, observed screen and state, proposed operation and proposed result. Distinguish link, create, rename, frame content edit and card edit. Preview content and card changes. A rename authorizes only the name. A link authorizes no content edit. On repeat setup reconcile the existing map and propose only actual changes.

After approval, check one screen and its card end to end. Verify the result before continuing in batches. Cover all approved rows, recording verified outcomes or explicit gaps. Prefer in-place renames, existing links and reusable components.

## Resolve, compare, write

1. **Resolve by scoped name.** Match the exact name inside the agreed file, page and section. A namesake elsewhere is valid. A unique new ID is a possible replacement. Compare the screen, state and contents against prior evidence before relinking. Resolve any content differences separately. Pause the item on an unexpected initial mismatch, multiple candidates or a vanished mapped frame. Never turn a disappearance into an approved gap.
2. **Compare separately.** Check the current app including local edits against the verified app, the frame against its prior appearance, and the card against its prior text. Observe behavior such as limits, eligibility, persistence and recovery even if the screen looks identical. Respect accepted differences. Leave unchanged content alone.
3. **Select the operation.** Verified approved app-only changes may update the current map within permission. A limit change may affect only the card. A refactor with the same outcome requires no card edit. Preserve Figma-only edits for reconciliation. When both sides changed, verify matching outcomes or present both versions to the owner. Outside the workflow correct only minor unambiguous differences within authority. Escalate substantial changes, ambiguous intent or conflicts without overwriting either side.
4. **Recheck immediately before each write.** Compare the actual destination with the reviewed state, including identity, contents and any naming collision. Defer intervening edits, even after approval. Create only an approved gap that is still empty. Keep independent items moving.
5. **Read back.** Verify the exact result, link and relevant behavior before advancing the saved comparison. If interrupted, inspect the destination first, including both old and proposed names for a rename. Verify an already completed operation and repair the map alone. Retry only a still-needed authorized operation on an unchanged target. If uncertain, defer the item. Report outstanding checks without replacing prior evidence.
