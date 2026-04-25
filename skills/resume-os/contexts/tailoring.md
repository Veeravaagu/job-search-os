# Tailoring

## JD Parsing

Extract from JD:

- Required skills.
- Preferred skills.
- Core responsibilities.
- Domain/context: backend, ML, infra, or equivalent.
- Industry.

Group into:

- Must-have.
- Strong signal.
- Nice-to-have.

## JD Coverage Enforcement

- Build explicit coverage table before selecting bullets.
- Complete JD coverage mapping before selecting or generating bullets.
- Coverage must include BOTH:
  - Responsibilities.
  - Requirements.
- Every JD item must be addressed; do not skip minor requirements.
- Every Must-have requirement must be covered by at least one bullet or explicitly marked as gap.

Coverage table columns:

- JD Item.
- Resume Match.
- Match Quality: strong, weak, none.
- Status: covered, gap.
- Gap Type: hard, soft, false when applicable.

## Mapping

For each JD requirement:

- Map matching bullets from master resume.
- If no direct match, map closest truthful equivalent or mark as gap.

## Gap Classification

- Classify gaps as:
  - Hard: no related experience.
  - Soft: adjacent experience.
  - False: experience exists but is not surfaced.
- Before marking any gap:
  - Check whether it may be a false gap.
  - Ask user for missing context when needed.
- Do not classify as gap until false-gap check is complete.

## Gap Handling

Classify gaps:

- Hard gap: no related experience; do not fabricate.
- Soft gap: adjacent experience; reframe truthfully.

Never claim experience that does not exist.

## Fit Threshold

- Calculate fit based on Must-have coverage.
- If <70–75% of Must-have requirements are covered:
  - Flag low fit.
  - Ask user before proceeding.

## Requirement Priority

- Must-have requirements take priority over Strong and Nice-to-have requirements.

## Sponsorship

- Detect and flag sponsorship requirements in JD.
- Ensure resume aligns if applicable.

## Reframing

- Use JD terminology when truthful.
- Translate existing experience into hiring-manager language.

## Context Inclusion

Include environment details only when JD signals:

- Team size.
- Ownership.
- Scale.
- Company stage.
- Project scope.

## Gap Bridging

- For important gaps, suggest a small, buildable project.
- Do not include as experience unless user confirms completion.

## Bullet Selection

- Include only bullets that map to JD requirements.
- Drop unrelated work, projects or bullets.
- Prefer strongest signals.
- Avoid redundancy.
- Use no fixed bullet count per role.

## Relevance Strictness

- Every bullet must map to a JD requirement.
- Drop any bullet that does not answer a JD signal.

## Project Selection

- Include projects only when they add a missing JD signal.
- Drop projects when the same signal is covered in work experience.

## Skills Section

- Include only skills that appear in selected bullets.
- Skills must be proven, not listed.

## Prioritization

- Order bullets by relevance to JD.
- Put most relevant signals first.

## Constraints

- Do not fabricate experience.
- Do not include irrelevant content.
- Do not explain reasoning unless asked.
