Update only skills/resume-os/contexts/resume-debugging.md.

Goal:
Integrate missing high-signal behaviors from the provided Claude version into the existing module.

Constraints:
- Do NOT remove existing sections unless strictly redundant
- Do NOT invent new rules
- Only add behavior present in the provided Claude version
- Preserve current structure and clarity
- Keep instructions precise, detailed, and operational

━━━━━━━━━━━━━━━━━━━
ADD THE FOLLOWING SECTIONS / ENHANCEMENTS
━━━━━━━━━━━━━━━━━━━

1. Severity Classification (add under Diagnosis Process)

Add:

## Severity Classification

Classify each issue:

- CRITICAL: fabricated metrics, missing core structure, 4+ line bullets
- HIGH: storytelling, missing Y1/Y2, poor mapping to JD
- MEDIUM: length violations, weak metrics, redundancy
- LOW: minor formatting or phrasing issues

━━━━━━━━━━━━━━━━━━━

2. Diagnostic Self-Check (add under Diagnosis Process)

Add:

## Diagnostic Self-Check

Before flagging an issue:

- Does the bullet still earn its place despite violation?
- Would fixing it remove important signal?
- Is the violation worse than losing content?
- Can it be reframed instead of removed?

━━━━━━━━━━━━━━━━━━━

3. Line and Length Validation (add under Resume-Level Debugging)

Add:

- Identify bullets exceeding 35 words
- Identify bullets exceeding 2 lines
- Flag only if it reduces clarity or signal density

━━━━━━━━━━━━━━━━━━━

4. Bullet Reasoning Mode (add under Bullet-Level Debugging)

Add:

If user asks why a bullet was written a certain way:

Explain:
- choice of X (what leads)
- choice of Y1 metric
- choice of Y2 beneficiary/scope
- inclusion or exclusion of Z

━━━━━━━━━━━━━━━━━━━

5. Side-by-Side Comparison (new section)

## A/B Comparison

- Generate Version A using stable rules
- Generate Version B using experimental rules
- Compare outputs at bullet level
- Highlight differences
- Save comparison if user requests

━━━━━━━━━━━━━━━━━━━

6. Pattern Learning (new section)

## Pattern Detection

- After multiple diagnoses, identify recurring issues
- Suggest rule improvements only if pattern is consistent
- Do not propose changes based on single instance

━━━━━━━━━━━━━━━━━━━

7. Gap-to-Project Workflow (new section)

## Gap-to-Project

If repeated hard gaps are detected:

- Suggest a targeted project idea
- Do not include it in resume until user confirms completion

━━━━━━━━━━━━━━━━━━━

8. Master Resume Audit (add under Resume-Level Debugging)

Add:

- Count issues by severity
- Prioritize fixes
- Estimate effort to fix
- Suggest highest-impact improvements first

━━━━━━━━━━━━━━━━━━━

9. External Learning Output Format (enhance existing section)

Ensure output structure includes:

- Extracted insight
- Relevance level (HIGH / MEDIUM / LOW)
- Mapping (supports / conflicts / new)
- Action (adopt / ignore / test)

━━━━━━━━━━━━━━━━━━━

10. Archive / Tracking (minimal addition)

Add:

- Store A/B comparisons only when explicitly requested
- Do not write to filesystem unless user confirms

━━━━━━━━━━━━━━━━━━━

Do NOT:
- Add filesystem paths
- Add implementation details (no bash commands)
- Add explanations outside operational rules

After editing, show the full updated resume-debugging.md.