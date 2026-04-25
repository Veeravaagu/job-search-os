# Output Formatting

## Inputs

Accept:

- Final resume content.
- Target output format.
- Company name.
- Role title.
- Job ID when available.
- Sanitized contact details.

## LaTeX Template

- Use `references/latex-template.tex` for LaTeX resume output.
- Use `assets/contact-info.template.json` as the contact schema.
- Do not insert private contact details unless user provides sanitized values.
- Do not use old `/mnt/skills/user/job-search-2026` paths.

## Validation

- Run `scripts/validate_latex.py` before compiling LaTeX.
- Run `scripts/compile_resume.sh` to compile PDF output.
- Compile twice.
- Extract text with `pdftotext` after compiling.
- Report validation failures with the exact failed check and required fix.
- Do not bypass validation unless user explicitly asks for draft-only output.

## Page Breaks

- Verify every page break position after text extraction.
- New pages must start at a heading or subheading.
- Do not allow page breaks mid-bullet.
- If a break falls mid-content, force `\pagebreak` before the affected section and reopen with `\section{Section (continued)}`.

## Bullet Layout

- Check for orphaned bullet markers after text extraction.
- Do not ship bullets with marker on its own line.
- Target max 2 lines per bullet.
- Allow 3 lines only when compression would remove a specific metric, named technology, or before/after signal.
- Never allow 4 lines.

## Hyperlinks

- Verify email, LinkedIn, GitHub, and portfolio links when present.
- Do not emit broken placeholder links in final output.

## File Naming

- Tailored resume: `Company - Role Title - JobID - Candidate Name.pdf` when Job ID is available.
- Tailored resume without Job ID: `Company - Role Title - Candidate Name.pdf`.
- Generic resume: `Candidate Name - Resume.pdf`.

## Output

- Return generated file path and validation status.
- Do not send output until validation passes.
