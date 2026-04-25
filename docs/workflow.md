# Workflow

This workflow keeps resume work practical, repeatable, and easy to roll back.

## Daily Use In Claude.ai Or Claude Code

1. Open the `job-search-os` repository.
2. Ask Claude to use the `resume-os` skill for the task.
3. Provide the job description, recruiter advice, resume draft, or question you want help with.
4. Claude reads the relevant context module from `skills/resume-os/contexts/`.
5. Claude uses the current state in `data/`.
6. Claude writes generated resumes to `outputs/`.
7. Claude updates logs, learning notes, or rule files only when the task calls for it.
8. Review the changes.
9. Commit the repo so GitHub preserves the new state.

## Common Tasks

### Tailor A Resume

Use this when applying to a specific job. Claude should use the job description, the master resume, stable rules, and any relevant experimental rules. The finished resume belongs in `outputs/tailored-resumes/`.

### Build The Master Resume

Use this when adding new experience, projects, metrics, or accomplishments. The working source of truth is `data/master-resume.md`.

### Write Or Debug Bullets

Use this when bullets feel weak, vague, too long, too technical, or not targeted enough. Claude should improve the bullet while respecting the current rule files.

### Debug Resume Rules

Use this when a pattern keeps failing or a rule seems outdated. Claude should propose changes carefully, track them in `data/rule-change-log.md`, and keep stable rules separate from experimental rules.

### Learn From Recruiter Advice

Use this when you get feedback from recruiters, hiring managers, resume reviewers, or credible external sources. Claude should summarize the lesson in `data/learning-log.md` and suggest rule updates only when appropriate.

## Persistence And Rollback

Git commits are the persistence mechanism. Commit after meaningful updates so GitHub keeps the history.

If a change does not work, use Git history to compare versions or roll back. Important dated snapshots can also be stored in `archives/`.

## Important Boundaries

- Do not store evolving user data inside `SKILL.md`.
- Do not fill resume rules unless the task specifically asks for rule work.
- Do not create extra skills.
- Do not use MCP in v1.
