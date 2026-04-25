# Bullet Writing

Generate high-impact bullets from raw input, improve weak bullets, debug broken bullets.

## Core Structure: X → Y1 → Y2 → Z

**X** = Action verb + what you built + scale/scope
- Numbers belong here: "5 services", "100–150 notifications/run", "12+ components"
- Example: "Built a Gmail API ingestion pipeline processing 100–150 notifications/run"

**Y1** = Direct measurable impact - before/after with specific numbers
- "reducing manual email triage from ~7 hrs/week to $<$1 hr/week (~85\%)"
- If no hard number: state what changed ("replacing X with Y")
- Never use explanation connectors: no "so that", "enabling", "allowing"

**Y2** = Business significance - hard factual anchor only
- Named beneficiary: "for department admins", "for a 4-engineer team"
- User count: "targeting 1000+ users"
- Team size: "across a 5-engineer founding team"
- Countable scope: "across 12+ frontend components"
- NOT explanation: never "so that users could...", "the primary interaction surface that..."
- If Y2 requires explanation - it's storytelling, cut it

**Z** = Tools and methodologies (see placement rules below)

## Z Placement Rules

Execute in order:

1. **Natural flow first:** If tool reads naturally in X or Y, keep it there
   - "Built a Gmail API ingestion pipeline..." - Gmail API natural in X
   - "with 80+ Jest test coverage" - Jest natural in Y2

2. **Redundancy check:** If tool appears elsewhere in same work experience section (across all bullets for that role), drop Z from this bullet

3. **When to keep Z:** Z adds unique tool not mentioned in X/Y1/Y2 of this bullet AND not elsewhere in this section

4. **Format:** Always ", using [tools]" at end when Z included

**Master vs Tailored Resume Z Rules:**
- **Master resume:** Always include Z with all tools
- **Tailored resume:**
  - Include Z if JD explicitly asks for tool AND tool not in X/Y1/Y2
  - Drop Z if redundant (tool already in X/Y1/Y2 OR elsewhere in section)
  - Drop Z if word count >35 and JD doesn't screen for it

## Numeric Style (Always Apply)

- Use numerals: "6 features" not "six features", "0" not "zero"
- Ranges: en-dash without spaces: "100–150", "10–40"
- Approximations: ~7, ~20ms, ~85\%
- Comparisons: LaTeX requires math mode for < and >
  - $<$100ms for "less than 100ms"
  - $<$1 for "less than 1"
- No comma in thousands for ranges: "1000+" not "1,000+"
- Percentages: keep \% symbol, use + for "or more" (80+)

## Line Length & Formatting

**Max 2 lines per bullet in LaTeX (mandatory)**
- Target: 25-35 words per bullet
- If 3 lines: compress until it fits 2
- Only allow 3 lines if reducing would remove: specific metric, named tech, or before/after that answers JD
- Even when 3 lines justified, cut everything else first
- Never 4 lines under any circumstance

**After pdftotext extraction (mandatory check):**
- Count lines per bullet
- Fix any at 3+ before sending
- Check for orphaned bullets (marker on separate line from text)

Orphaned bullet pattern to scan for:
```
  •
  [blank line]
  [text on next line]
```
Root cause: bullet wraps to exactly 3 lines. Fix: shorten until it sits cleanly on 2 lines.

## Storytelling - Never Allowed

**Prohibited language:**
- "the primary interaction surface that distinguished..."
- "enabling faster decision-making for analysts"
- "so that users could..."
- "in order to..."
- "allowing teams to..."
- "because..."
- "instead of..."

**What to do instead:**
- State facts only
- Named beneficiaries with hard numbers
- Before/after with metrics
- Architectural facts

**Test:** If phrase explains *why* something matters rather than *what* happened - it's storytelling. Cut it.

## Job Duties vs Impact (Never Write Duties)

**Job duties (prohibited):**
- "Responsible for maintaining the backend"
- "Participated in code reviews"
- "Assisted with testing"

**Impact/value (required):**
- What you built + scale
- What changed (before/after)
- Who benefited

Bullets must answer: What value did this bring? What would be worse without this?

## Value and ROI Standard

Every bullet must answer 3 questions:
1. What value did this person bring to role/team/business?
2. What would have been worse, slower, or broken without this work?
3. What is potential ROI of hiring this person vs someone else?

Before writing any bullet ask:
- Does this convey context a recruiter outside my industry can evaluate?
- Does this show what business/team gained, not just what I did?
- Does this reduce hiring risk - "can this person solve our problem"?
- Is before/after visible, even implicitly?
- Would non-technical hiring manager understand why this matters?

If answer to any is no, rewrite or cut.

Resume must make candidate as safe as possible to hire. Every line should move reader closer to "this person has done this before, they can do it for us, we know what we're getting."

## Metrics Standard

Before including any metric, verify all 4:
1. Shows scale, wider context, budget, or time period
2. Recruiter unfamiliar with candidate understands why it matters
3. Defensible in interview (before/after/how measured)
4. Answers "can this person solve our problem"

Same metric used only once across entire resume.

## Writing Rules

- Start with strong action verb
- Use past tense
- One core signal per bullet
- Remove filler words
- Avoid repetition across bullets
- Use adjectives only with evidence
- No em dashes (—) as bridges between action and result
- No hyphens in compound adjectives (e.g. "disk-backed", "fault-tolerant", "real-time")
- No multi-signal bullets: separate complex work into multiple bullets

## Debugging

When given weak bullet:

1. Identify missing X, Y1, Y2, or Z
2. Remove vague verbs
3. Add concrete system detail
4. Add available metrics
5. Apply 2-line max compression
6. Rewrite to meet structure

Return only improved bullet.

If debugging explicitly requested, briefly state missing parts before fix.

## Compression

- Remove filler words
- Prefer numbers over words
- Keep one signal per bullet
- Drop Z when redundant or over length
- Use upper limit of ranges only when compressing (5-10M → 10M)

## Formatting

- Use en-dash for ranges and connections
- Use \%, not "percent"
- Avoid unnecessary commas
- Hyphenate compound adjectives only when grammatically required
- Keep punctuation minimal and consistent
- Avoid parentheses unless essential
- Do not use semicolons

## Constraints

- Do not fabricate experience
- Do not combine multiple signals into one bullet
- Do not explain reasoning unless asked
- Never justify - result stands alone
