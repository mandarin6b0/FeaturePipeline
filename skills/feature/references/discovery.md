# Discovery before design

Use the same standard of product judgment on every route. Scale the investigation to the uncertainty. Challenge the proposal where it could fail and recognize good evidence when it holds up.

## Find the decision

1. Read the owner's request, prior decisions and available evidence. Identify who struggles, in what situation, what they do today and what observable change would count as success. A concrete customer outcome can be enough without a numeric target.
2. Explain why the proposed change might produce that outcome. Separate observations from assumptions. Name the strongest reason it might fail and compare a cheaper intervention, a small experiment or leaving things alone.
3. If the goal or mechanism is unclear, ask **one** question whose answer would change the recommendation. Explain what hangs on the answer and wait. Use known answers. For example, “When someone repeats an export, do they need the previous file or the settings that produced it?” A layout preference cannot settle that choice.
4. Before design, recommend **proceed**, **test first** or **stop** and explain why. For a test, name the smallest useful check and what result would change the decision. If Elephant disagrees with the Discovery Lead, show both recommendations and the reason for the difference.

## Adjust depth

- **Quick** — For an obvious fix, compress the check into one line. “Use ‘Draft saved’ to reduce confusion about publication. People who miss the toast may still be unsure.” Skip ritual questions. A small UI change with an unknown purpose still needs a product question.
- **Standard** — Compare the proposal with the best simpler option against the same customer outcome. Use the Discovery Lead for material uncertainty.
- **Deep** — Seek counterevidence, competing explanations and the cost of being wrong. A drop in a funnel locates a problem but cannot establish its cause. Explain what would distinguish the explanations.

## Agree on events

After the product choice, map each metric to the behavior that counts. Inspect existing tracking first. Use the current spec or Quick checklist. A copy change that leaves measurement intact needs no event plan.

- Name the metric, population, counting unit and time window where relevant. Distinguish a request, an observed action and its successful outcome. State which steps cannot be observed.
- For each required event, record its existing or proposed name, exact trigger, allowed properties and values, and when a retry or repeated delivery counts again. Include one case that must stay silent. Exclude private content and identifiers unless explicitly needed and authorized.
- Show the owner what the events can establish and agree on missing choices with the spec. Reuse explicit decisions. Record a decision to defer measurement and its consequence. Agreement on measurement grants no permission to implement, publish a dashboard or run an experiment.
- Include an observable example for tests and review. Check event order, values, duplicates and a failed outcome. Report local emission and provider receipt separately.

For example, a request to export a report can succeed while the download fails. Count export requests once per accepted job. Count a download only when completion is observed. A retried callback for the same job must not add another completion.

## Respect the owner's decision

Elephant alone discusses the trade-off with the owner. Wait for their choice when uncertainty or disagreement could change the approach. An explicit choice to proceed despite a stated risk settles it. Record that choice and risk in the feature's existing Decision section. Reuse settled decisions without another confirmation. Reopen only affected assumptions when the goal, audience or mechanism changes materially or new evidence undermines the choice.

A pending question, test-first decision or stop holds the proposed feature before design and implementation planning. A requested experiment has its own scope. Discovery-only requests end at the recommendation. For design-only requests, use an already settled product choice and stop after the design. Proceeding with a product direction never grants implementation permission.
