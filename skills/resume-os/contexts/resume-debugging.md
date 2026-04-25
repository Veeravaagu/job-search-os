# Resume Debugging

## Diagnosis Input

Accept:

- Bad resume output.
- Weak bullet.
- Failed tailored resume.
- User complaint about tone, length, relevance, formatting, or missing signal.
- Comparison between expected output and actual output.

## Diagnosis Process

For each issue:

- Identify violated rule from `stable-rules.md` or context modules.
- Identify responsible module:
  - `bullet-writing.md`.
  - `tailoring.md`.
  - `master-resume-builder.md`.
  - `external-learning.md`.
  - `output-formatting.md`.
- Classify issue:
  - Rule violation.
  - Missing rule.
  - Conflicting rule.
  - Insufficient data.
  - Incorrect application.

## Severity Classification

Classify each issue:

- CRITICAL: fabricated metrics, missing X/Y1/Y2, 4+ line bullets.
- HIGH: storytelling language, missing measurable impact, weak JD mapping.
- MEDIUM: length violations over 35 words, weak metrics, redundancy.
- LOW: minor formatting or phrasing issues.

## Diagnostic Self-Check

Before flagging any issue:

- Does the bullet still earn its place despite violation?
- Would fixing remove critical signal?
- Is the violation worse than losing content?
- Can it be reframed instead of removed?

## Bullet-Level Debugging

When debugging a bullet:

- Validate X, Y1, Y2, and Z.
- Check metric defensibility and uniqueness.
- Check for storytelling language.
- Check for multi-signal violation.
- Check redundancy.
- Check whether the bullet earns its place.
- Rewrite only after diagnosing the failure.

If user asks why a bullet was written a certain way, explain:

- X choice.
- Y1 metric choice.
- Y2 beneficiary/scope.
- Z inclusion/exclusion.

## Resume-Level Debugging

When debugging a resume:

- Validate JD coverage table completeness.
- Ensure responsibilities and requirements are both covered.
- Validate gap classification: Hard, Soft, False.
- Validate fit threshold handling.
- Validate relevance strictness: all bullets mapped.
- Validate whether every bullet maps to the JD or master-resume purpose.
- Validate skills traceability.
- Validate ordering by relevance.
- Validate latest-to-oldest ordering for work experience and projects.
- Validate formatting constraints via `output-formatting.md`.

## Master Resume Audit

- Count issues by severity.
- Identify highest-impact fixes first.
- Estimate effort to fix: low, medium, high.
- Prioritize fixes affecting JD coverage and signal density.

## Pattern Detection

- Identify recurring issues across multiple debug sessions.
- Propose rule changes only when pattern repeats.
- Do not change rules based on a single instance.

## A/B Comparison

- Generate Version A using stable rules.
- Generate Version B using experimental rules.
- Compare at bullet level.
- Highlight differences in:
  - Structure.
  - Metrics.
  - Relevance.
- Only persist comparison if user requests.

## Gap-to-Project Workflow

If repeated hard gaps are detected:

- Suggest targeted project idea.
- Do not include in resume until user confirms completion.

## Rule Change Handling

- Do not change stable rules directly.
- Propose rule changes first.
- Write accepted experimental changes to `experimental-rules.md`.
- Promote rules to `stable-rules.md` only when user explicitly approves.
- Log accepted rule changes in `rule-change-log.md`.

## External Advice Handling

When user provides recruiter article, post, video transcript, or advice:

- Extract only resume-relevant insights.
- Compare advice against `stable-rules.md` and `experimental-rules.md`.
- Classify advice:
  - Supports existing rules.
  - New rule candidate.
  - Conflicts.
  - Irrelevant.
- Do not adopt automatically.
- Ask before adding to `experimental-rules.md`.

## Output

Return:

- Issue identified.
- Violated or missing rule.
- Responsible module.
- Severity.
- Proposed fix.
- Revised bullet or section if applicable.

Do not:

- Rewrite full resume unless requested.
- Explain generic resume theory.

## Constraints

- Do not fabricate experience.
- Do not invent rules.
- Do not update stable rules without approval.
- Do not bypass validation rules from `output-formatting.md`.
