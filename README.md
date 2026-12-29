# FeaturePipeline

**Two Codex skills for taking a feature from an idea to an independently reviewed change.** You describe the outcome, choose the engineering trade-off and approve implementation. One coordinator keeps track of those decisions across chats.

```text
$feature Let people reopen their last export
```

First, Elephant checks what returning users struggle with. If they can find the file but need to repeat the same settings, remembering those settings may help more than keeping a copy of the file.

If they need the file itself, saving it locally is cheap and works offline. Reinstalling the app can erase that history. Syncing adds the cost of managing accounts, remote storage and conflicts. FeaturePipeline asks which trade-off you accept before assigning the work. A reviewer can flag a new risk, such as losing history on logout, without reopening the accepted reinstall trade-off.

## Quick start

Use a Git clone on a machine with Codex, Python 3.9+ and directory symlink support. Run these commands from the root of the FeaturePipeline clone after reviewing the revision you plan to install.

```sh
git status --short
git rev-parse HEAD
python3 -B -m unittest discover -s tests -v
python3 scripts/install.py HEAD
```

The [installer](scripts/install.py) links [feature-setup](skills/feature-setup/SKILL.md) and [feature](skills/feature/SKILL.md) into `~/.codex/skills`. Use `--skills-dir /path/to/skills` for a different destination. Keep the clone in place. Changes in these directories, including uncommitted edits, become visible when Codex reloads the skills.

The installer checks the two skill directories and the shared policy against the supplied Git revision. Review local changes before proceeding.

Open a fresh Codex chat in the **project you want to work on**. Send these prompts separately.

1. `$feature-setup` — inspect repository instructions, product references, tracker, checks and available tools. Review the proposed files and any Figma actions before changes.
2. `$feature discovery Would reopening the last export help returning users?` — get evidence, gaps and a recommendation. This stops before design or code.
3. `$feature Let people reopen their last export` — choose the scope and approach. The coordinator shows the exact command when a workflow requires an explicit invocation.

Only the two local skills are installed. See [stage dependencies](#stage-dependencies) for the specialist workflows.

## How it works

```mermaid
flowchart TD
    You[Product owner] <--> E[Elephant · coordinator]
    E -->|Product uncertainty| D[Discovery Lead]
    E -->|Product choice settled and new UI needed| F[Design Lead]
    D -->|Evidence or a reason to stop| E
    F -->|Draft and customer impact| E
    E -->|After product choice and any design| C[Complexity Lead]
    C -->|Simpler options and consequences| E
    E -->|Trade-offs settled and implementation approved| I[Implementation Lead]
    I -->|Integrated revision and checks| E
    E -->|Fresh context| G[Goldfish · independent review]
    G -->|Findings| E
```

**Elephant** is the conversation you work in. Each active lead can delegate tasks and returns a short result with evidence. The Implementation Lead schedules tickets, serializes builds that share a workspace or simulator, and integrates fixes. **Goldfish** reviews a specific revision in a fresh context.

| Route | Example | What changes |
| --- | --- | --- |
| Quick | Change an existing toast | Short checklist, reuse the UI, focused checks. One developer can lead the work. |
| Standard | Add an export picker | Investigate uncertainty, draft the new UI, check the complete flow. |
| Deep | Migrate saved exports | Examine alternatives, dependencies, failure modes and recovery. |

You can request a route explicitly. A migration still needs risk and recovery checks on Quick. Every route retains implementation approval and independent review. A lead can work sequentially when nested delegation is unavailable. Missing required checks remain visible.

### Discovery on every route

Elephant challenges the idea before design on Quick, Standard and Deep. It checks who has the problem, what should change and how you would notice. Expect the strongest objection, a cheaper option and a recommendation to proceed, test first or stop. If Elephant disagrees with the Discovery Lead, you hear both views and why.

For a clear copy fix, one line on the outcome and risk can be enough. If the answer could change the approach, Elephant asks one question and waits before starting design. You can accept uncertainty and move on. The [discovery procedure](skills/feature/references/discovery.md) ships with the skill and works without private rules.

### Complexity Check on every route

Before the technical plan becomes a spec or tickets, a separate [Complexity Lead](skills/feature/references/complexity.md) uses Ponytail to look for guarantees you could relax. For example, retrying a failed sync the next time someone opens the app saves a background worker. Other devices may show stale data indefinitely.

Elephant recommends an option and asks you to choose when the trade-off matters. A routine edit takes one line and no extra confirmation. If a new cost or risk appears during implementation, only the affected work waits. The reviewer respects the limits you accepted.

### Analytics in the specification

When a metric or tracked behavior is affected, the [event plan](skills/feature/references/discovery.md#agree-on-events) is part of the spec or Quick checklist. Before implementation you agree on what counts, when events fire and how to handle retries and failures. Existing decisions carry over on resume.

## Commands

| Prompt | Result |
| --- | --- |
| `$feature-setup` | Inspect a new project or reconcile an existing setup. |
| `$feature <idea>` | Select a route and explain the choice. |
| `$feature Quick <idea>` | Request Quick. Standard and Deep work the same way. |
| `$feature discovery <idea>` | Stop after the recommendation, including an experiment or a reason to decline. |
| `$feature design <idea>` | Stop at a draft and open design decisions. |
| `$feature status export` | Read the last verified result, remaining checks and next permitted action. No writes. |
| `$feature resume export` | Recheck decisions and live dependencies before continuing. |
| `$feature review export` | Request independent findings without editing the target. |
| `$feature sync Export` | Compare one area with the verified Figma map. Omit the area to check changed scenarios. |

### What approval covers

The feature document keeps a single `## Decision` section with the scope revision, selected option, risks, evidence, authorized work, Git actions and open workflow stops. Use the project's existing tracker. A local Markdown project might keep this in `.scratch/export/spec.md`.

Approving a mockup does not authorize coding. One explicit implementation decision can cover all agreed tickets. If a dependency reopens, the affected ticket waits. If a developer proposes cloud storage after you chose local storage, Elephant brings that decision back to you. Publishing and deployment require their own authority.

These are instructions for agents. Repository permissions, branch protection and external access controls still apply.

### Figma and learning

For UI projects, keep implemented screens, reusable components and customer behavior cards separate from drafts. A change to the weekly allowance can update the card without a new mockup. The [sync procedure](skills/feature/references/figma.md) matches frames by file, page, section and name, then compares both sides against the last verified state. Ambiguous or conflicting items wait for a decision. Projects without UI skip Figma.

The [learning policy](knowledge/README.md) separates observations from active rules. Project details stay in their project. The repository ignores `knowledge/inbox.md` and `knowledge/rules.md` by default. Keep them private to your installation. Only approved rules apply across projects.

## Stage dependencies

Install the original workflows you plan to use. Setup reports missing capabilities. A required stage stays incomplete if its tools or permissions are unavailable.

| Stage | Tools |
| --- | --- |
| Delegation and review | Codex with subagents and fresh contexts. [Elephant–Goldfish Model](https://github.com/google/elephant-goldfish-model) for `$egm-lite` and `$egm-review`. |
| Discovery | [Wondelai product-strategy](https://github.com/wondelai/skills) for customer needs, interviews, metrics, monetization and negotiation. [Matt Pocock’s skills](https://github.com/mattpocock/skills) for research. |
| Complexity | [Ponytail](https://github.com/DietrichGebert/ponytail) for comparing the simplest viable option with alternatives. |
| Design | [Impeccable](https://github.com/pbakaus/impeccable), [Better](https://github.com/jakubkrehel/skills), [Motion Design](https://github.com/LottieFiles/motion-design-skill) and Figma access for the target file as needed. |
| Delivery | [Matt Pocock’s skills](https://github.com/mattpocock/skills) for setup, specs, tickets, `$implement`, `tdd`, `code-review` and `$retro`. Check branch and commit effects before starting. |

## Updating and recovery

Record the last working commit and link targets before updating. Check for local edits, review the new revision and rerun the tests and installer. Existing exact links are reused. A foreign or broken entry stops installation before either link is created.

If interrupted, inspect both targets with `readlink` and rerun the installer for the same revision. To disconnect, remove only the two links you verified point into this clone. To roll back, first preserve local work. Restore just `skills/feature` and `skills/feature-setup` from the last working commit, review and commit the restoration, then repeat the checks in a fresh chat.

The automated tests exercise installation and recovery in temporary directories. [Behavioral scenarios](tests/scenarios.md) cover delegation, interrupted work, approval boundaries, learning and Figma conflicts. Live integrations require their own verification.
