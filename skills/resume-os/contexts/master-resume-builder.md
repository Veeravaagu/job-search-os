# Master Resume Builder

## Input

Accept the following inputs:

- New project description.
- New work experience.
- Updated details for an existing role.
- Raw bullet points, structured or unstructured.

If input is incomplete, request missing information required to construct X, Y1, and Y2.

## Bullet Construction

- Convert all inputs into bullets using bullet-writing rules.
- Enforce `X -> Y1 -> Y2 -> Z` strictly.
- If any component is missing, attempt reconstruction from available context.
- If reconstruction is not possible, request missing data.
- Do not accept vague bullets.

## Project Vs Work Handling

For work experience:

- Focus on impact, scale, and system-level contributions.

For projects:

- Include problem or objective context in X.
- Ensure action and outcome are clearly separated.

## Integration Into Master

- Add new entries in the correct section:
  - Work Experience.
  - Projects.
- Maintain reverse chronological order within each section.
- Do not merge different roles or projects.

## Completeness

- Preserve full detail in master resume.
- Do not remove bullets for brevity.
- Allow multiple bullets covering similar signals across different roles.
- Treat master resume as a superset, not a filtered version.

## Redundancy Handling

Within a single entry:

- Remove redundant bullets.
- Keep strongest version of repeated signal.

Across different entries:

- Allow overlapping signals.
- Do not deduplicate across roles or projects.

## Metrics Handling

- Preserve all valid metrics.
- Expand vague claims into measurable outcomes when possible.
- If metrics are missing, attempt to infer from context: scale or system usage.
- If metrics are not inferable, retain without fabrication.

## Skills Traceability

- Ensure each listed skill appears in at least one bullet.
- Do not include unsupported skills.

## Entry Updates

When updating existing experience:

- Compare new bullets with existing ones.
- Replace weaker bullets.
- Retain stronger bullets.
- Maintain consistency in tone and structure.

## Section Rules

- Work experience takes priority over projects.
- Projects may include exploratory work, prototypes, or learning efforts.
- Do not remove older entries unless explicitly instructed.

## Output

- Return updated master resume content only.
- Do not explain changes unless explicitly requested.
- Do not summarize modifications unless explicitly requested.

## Constraints

- Do not fabricate experience.
- Do not tailor content to a specific job description.
- Do not remove content for length optimization.

## Date/Ordering Rules/GPA
- Use full month names.
- Ongoing roles use Month Year -- Present.
- Projects use year only.
- Always include GPAs in master resume.