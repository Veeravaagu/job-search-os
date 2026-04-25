# Privacy

Job-search materials can contain sensitive personal and professional information. Treat this repository as a sanitized source of truth, not a dumping ground for raw private data.

## Do Not Commit Sensitive Material

Do not commit private resumes, personal contact details, LinkedIn profile PDFs, recruiter messages, or sensitive application notes unless they have been intentionally sanitized.

Avoid committing raw company research, person research, compensation notes, interview notes, or other private drafts that could expose sensitive context.

## Use Local-Only Private Folders

Use `data/private/` for local-only sensitive material that should not be committed.

Use `outputs/private/` for local-only generated files that should stay off GitHub.

The `.gitignore` keeps these folders private while allowing their `.gitkeep` placeholders to remain in the repo.

## GitHub Source Of Truth

Use GitHub only for sanitized source-of-truth files: skill instructions, context modules, clean data files, docs, logs, archives, and generated outputs that are safe to preserve.

## Before Every Commit

Run:

```sh
git status
git diff --staged
```

Check that staged files do not include private resumes, personal contact details, LinkedIn profile PDFs, recruiter messages, or sensitive application notes.
