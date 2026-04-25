# Architecture

`job-search-os` is a GitHub-persisted skill system for resume workflows. The repository is the source of truth, and Git commits provide persistence, history, and rollback.

## Main Pieces

### Skill

There is one Claude Skill:

- `skills/resume-os/`

`SKILL.md` is the orchestrator only. It should explain how Claude should route work, which files to read, and where outputs belong. It should not store evolving user data.

### Context Modules

Context modules live in `skills/resume-os/contexts/`.

They hold task-specific procedures, such as how to tailor a resume, build the master resume, improve bullets, debug resume issues, or learn from recruiter advice. These files keep detailed workflows out of `SKILL.md`.

### Data

User-specific state lives in `data/`:

- `master-resume.md`: the evolving source resume.
- `stable-rules.md`: accepted rules that should usually be followed.
- `experimental-rules.md`: rules being tested.
- `rule-change-log.md`: history of rule changes.
- `learning-log.md`: recruiter advice, observations, and useful lessons.

No data should be stored inside `SKILL.md`.

### Logs

`logs/application-log.jsonl` will track future applications. Each line can represent one application event, making it easy to append history over time.

### Outputs

`outputs/` stores generated resumes:

- `outputs/tailored-resumes/`
- `outputs/generic-resumes/`

Generated files belong here, not inside the skill or data files.

### Archives

`archives/` stores dated versions of important artifacts:

- `archives/master-versions/`
- `archives/rule-versions/`

Use archives when a version should be preserved outside the current working files.

## V1 Boundaries

V1 does not use MCP. The repo, local files, and GitHub are enough for persistence.

V1 focuses on:

- Resume tailoring.
- Master resume building.
- Bullet writing and debugging.
- Resume debugging and rule improvement.
- External learning from recruiter advice.
