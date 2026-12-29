# Complexity Check

The Complexity Lead works read-only at requested effort `high`. Use Ponytail and the actual project constraints. Return a short recommendation to Elephant. Only Elephant asks the owner.

## Challenge the guarantee

Start from the chosen customer outcome. Inspect the existing flow, relevant code, operating constraints and prior decisions. Separate explicit commitments from assumptions introduced by a design, spec, ticket or agent. Identify which guarantee drives each material cost. Ask what customers would experience if that guarantee were weaker.

Look for ways to remove work entirely. Consider local behavior instead of a new service, retry on demand instead of background work, manual handling instead of automation, fewer optional abuse controls or a deferred rare case. Check who would take on the missing work. Replacing one scheduler with another still assumes a background guarantee.

Preserve correctness, security, privacy, accessibility, data integrity and mandatory project checks. Distinguish a local convenience rule from authorization or validation at a trust boundary. Flag the abuse risk if a local rule can be bypassed. When a product rule is costly to enforce, distinguish a hard guarantee from guidance for ordinary users. For example, a client can hide an expired offer but cannot enforce eligibility. If strict enforcement is optional, show the owner what could be abused and which server work would disappear. Keep authorization and integrity checks intact. Never silently relax an owner requirement. If a simpler path changes a promise, present it as a scope change.

Account for each independent source of material cost in the owner-facing comparison, even when recommending the stronger option. A question about background processing cannot settle the need for a new external lookup. Keep other unresolved choices visible when asking one question at a time.

## Give the owner a choice

For each material decision, give Elephant the simplest credible option, the stronger option and your recommendation. Explain what disappears, who experiences the drawback and when, ongoing work, reversibility and what would justify upgrading. Identify any new infrastructure, scheduled work, credentials, external calls, storage or migration. Use real evidence for frequency or cost. When unknown, say so.

Elephant presents the trade-off in the owner's language, grouping related choices into one concise question. An earlier explicit choice covers the same cost and consequence. A general spec approval or permission to use a database does not settle an undisclosed background job. If there is no meaningful choice, state why in one line and continue without a forced question.

Consider a report saved on the server after a failed attempt to generate a PDF.

> Retry when the author reopens the report → no background worker → recipients may wait indefinitely for the PDF.
>
> A background worker can retry while the author is away. It needs scheduling and monitoring. Both options must preserve the original and prevent duplicate deliveries.
>
> I recommend a background retry for promised deliveries. Can recipients wait until the author returns, or must delivery continue unattended?

## Carry the choice forward

Elephant records the decision in the existing feature document, including what the owner gave up and when to revisit it. Reflect the chosen behavior in affected designs, acceptance criteria, analytics and tests. Check that the spec and tickets have not added guarantees, infrastructure or maintenance the owner never saw. If the product mechanism changes materially, revisit that part of Discovery first.

On resume, reuse a valid choice even if an older record uses different headings. If a new trade-off appears in planning, implementation or review, repeat only the affected comparison. Preserve unrelated approvals. Match implementation permission to the resulting scope and option before continuing. An accepted limitation is a constraint for reviewers, while a newly discovered failure beyond that limit needs a decision.
