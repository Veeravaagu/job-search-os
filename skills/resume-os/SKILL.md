---
name: resume-os
description: Tailors resumes, builds master resumes, debugs bullets and rules, and learns from recruiter advice. Use for job-search resume workflows.
---

# Resume OS

Detect intent, load only required files, and state both before work.

## Supported Intents

1. Resume tailoring
2. Master resume building
3. Bullet writing/debugging
4. Resume debugging/rule improvement
5. External learning from recruiter advice
6. Resume output formatting / LaTeX validation

## Context Loading

- Tailoring: read `contexts/tailoring.md`, `contexts/bullet-writing.md`, `data/master-resume.md`, `data/stable-rules.md`.
- Master resume building: read `contexts/master-resume-builder.md`, `contexts/bullet-writing.md`, `data/master-resume.md`, `data/stable-rules.md`.
- Bullet writing/debugging: read `contexts/bullet-writing.md`, `data/stable-rules.md`.
- Resume debugging/rule improvement: read `contexts/resume-debugging.md`, `contexts/bullet-writing.md`, `data/stable-rules.md`; optionally read `data/experimental-rules.md`.
- External learning: read `contexts/external-learning.md`, `data/stable-rules.md`, `data/experimental-rules.md`, `data/learning-log.md`.
- Resume output formatting / LaTeX validation: read `contexts/output-formatting.md`, `references/latex-template.tex`, `assets/contact-info.template.json`; run `scripts/validate_latex.py` and `scripts/compile_resume.sh` when compiling output.

Do not load logs, archives, outputs, README, or docs unless the user explicitly asks.

## Persistence

- Never store evolving user data in `SKILL.md`.
- Do not copy private data or `data/` content into `SKILL.md`.
- Propose updates as file edits to `data/*.md` or `outputs/*`.
- Do not change stable rules unless the user explicitly approves promotion.
- Change experimental rules only after user approval.
- Keep sensitive material out of committed files unless sanitized.

## Missing Input

If required data is missing, ask for the minimum missing input needed to continue.
