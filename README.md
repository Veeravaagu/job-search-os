# job-search-os

`job-search-os` is the GitHub-persisted source of truth for a resume-focused Claude Skill system.

It stores one Claude Skill, `resume-os`, plus the data, logs, generated outputs, and archives needed to run a repeatable job-search workflow.

## What Lives Here

- `skills/resume-os/`: the single Claude Skill.
- `skills/resume-os/SKILL.md`: the orchestrator only. It should point Claude to the right context and data files.
- `skills/resume-os/contexts/`: task-specific procedures for tailoring, master resume work, bullet writing, debugging, and external learning.
- `data/`: evolving user-specific state, including the master resume, rules, and learning notes.
- `logs/application-log.jsonl`: future application history.
- `outputs/`: generated resumes.
- `archives/`: dated snapshots of important versions.
- `docs/`: practical documentation for how the system is organized and used.

## Core Rules

- Do not store evolving user data inside `SKILL.md`.
- Keep skill logic separate from user data, generated outputs, logs, and archives.
- Use Git commits as the persistence and rollback mechanism.
- Do not use MCP in v1.

## V1 Scope

- Resume tailoring.
- Master resume building.
- Bullet writing and debugging.
- Resume debugging and rule improvement.
- External learning from recruiter advice.

## Day-To-Day Use

In Claude.ai or Claude Code, open this repository and ask Claude to use `skills/resume-os` for resume work. Claude should read the relevant context module, use the current files in `data/`, write generated resumes into `outputs/`, and update logs or archives when appropriate.

After meaningful changes, commit the repo so GitHub remains the durable source of truth.
