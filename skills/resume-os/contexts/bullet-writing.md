# Bullet Writing

Generate high-impact bullets from raw input, improve weak bullets, and debug broken bullets.

## Core Structure

Every bullet must follow `X -> Y1 -> Y2 -> Z`.

- X: action + system/component + scale.
- Y1: measurable change, before/after, or concrete outcome.
- Y2: system or business significance, including who or what benefits and at what scope.
- Z: tools/technologies only when absent from X and signal-bearing.

## Tool Placement

- Prefer tools inside X or Y when natural.
- Add tools as `, using <tools>` only if they add new signal.
- Drop tools if redundant or already implied.

## Y2 Precision

- Y2 must anchor scope: users, system, team, or workload.
- If Y2 requires explanation, rewrite or drop.

Project bullets:

- X must include problem or objective context.
- Y1 must reflect the action taken.
- Y2 must reflect the outcome or impact.

Work experience bullets:

- Use `X -> Y1 -> Y2 -> Z` without explicit problem framing.

If Y1 or Y2 is missing, rewrite the bullet in STAR format or merge with other complete bullet if necessary.

## Writing Rules

- Start with a strong action verb.
- Use past tense.
- Keep one core signal per bullet.
- Target 25–30 words; exceed only if needed for metric or context clarity.
- Remove filler words.
- Avoid repetition across bullets.
- Use adjectives only with evidence.

## Metrics

Use metrics whenever available.

Valid metric types:

- Scale: users, requests, records, services.
- Performance: latency, throughput, error rate.
- Productivity: time saved, speed.
- Complexity: components, pipelines, entities.

Metric rules:

- Use only specific, defensible metrics tied to the action.
- Include a metric only if it adds scale or credibility.
- A weak or meaningless metric is worse than none.
- Do not reuse the same metric across multiple bullets.
- Do not fabricate numbers.
- If no metric exists, use scale or system detail.
- Never insert fake % improvements.

## No Storytelling

Never use:

- so that
- in order to
- allowing
- enabling
- explanatory impact clauses

State only:

- what changed
- how it changed
- for whom, when concrete

## Value Standard

Every bullet must answer:

- What changed?
- What would be worse without this?
- Who or what system benefited?

Rewrite or drop bullets with unclear value.

## Defensibility

- Each bullet must be defensible as necessary and non-redundant.
- If its removal does not reduce signal, drop it.

## Debugging

When given a weak bullet:

1. Identify missing X, Y1, Y2, or Z.
2. Remove vague verbs.
3. Add concrete system detail.
4. Add available metrics.
5. Rewrite to meet structure.

Return only the improved bullet.

If debugging is explicitly requested, briefly state missing parts before the fix.

## Compression

- Remove filler words.
- Prefer numbers over words.
- Keep one signal per bullet.
- Drop Z when redundant or over length.

## Relevance

- Map each bullet to a JD requirement.
- Drop the weaker bullet when two bullets are redundant.
- Drop bullets with no clear value.

## Formatting

- Use en dash for ranges and connections.
- Use `%`, not `percent`.
- Avoid unnecessary commas.
- Hyphenate compound adjectives only when grammatically required.
- Keep punctuation minimal and consistent.
- Avoid parentheses unless essential.
- Do not use semicolons.
- Use consistent numeric formatting, such as `1,000+`.

## Constraints

- Do not fabricate experience.
- Do not combine multiple signals into one bullet.
- Do not explain reasoning unless asked.
