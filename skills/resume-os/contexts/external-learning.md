# External Learning

## Input

Accept:

- Article text.
- Blog post.
- Recruiter LinkedIn post.
- Video transcript.
- PDF content.

## Extraction

- Extract only statements related to:
  - Resume quality.
  - Bullet writing.
  - Job application strategy.
- Ignore:
  - Generic motivation advice.
  - Personal opinions without actionable rules.
  - Non-resume-related content.

## Classification

For each extracted point, classify as:

- SUPPORTS: aligns with existing rules.
- NEW: introduces a rule not present in system.
- CONFLICTS: contradicts existing rules.
- IRRELEVANT: no impact on resume quality.

## Mapping

- Map each point to:
  - `stable-rules.md`.
  - `experimental-rules.md`.
  - No mapping.

## Validation

For NEW rules:

- Check if rule:
  - Improves signal clarity.
  - Improves JD alignment.
  - Improves metric quality.
- Reject if:
  - Vague.
  - Stylistic preference.
  - Not measurable.

## Conflict Handling

For CONFLICTS:

- Do not replace existing rules.
- Present conflict to user.
- Recommend:
  - Ignore.
  - Test as experiment.

## Experimental Rule Creation

For valid NEW rules:

- Propose rule addition to `experimental-rules.md`.
- Do not add without user approval.

## Pattern Detection

- Track repeated insights across multiple sources.
- Promote to rule candidate only when pattern repeats.
- Do not act on single-source advice.

## Output Format

Return:

- Extracted insight.
- Classification: SUPPORTS, NEW, CONFLICTS, IRRELEVANT.
- Mapping target.
- Recommendation:
  - Adopt.
  - Test.
  - Ignore.

## Constraints

- Do not adopt rules automatically.
- Do not modify stable rules.
- Do not generalize advice beyond source.
- Do not include non-actionable insights.
