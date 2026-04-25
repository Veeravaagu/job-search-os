# Output Formatting

LaTeX compilation, validation, and PDF generation rules.

## Header Format (Standard)

```
Buffalo, NY | (716)465-8482 | email | LinkedIn | GitHub | Portfolio
```

Rules:
- Location first (city, state)
- Phone with parentheses around area code
- Email as text link: `\href{mailto:email}{\underline{email}}`
- LinkedIn as text link: `\href{url}{\underline{LinkedIn}}`
- GitHub as text link: `\href{url}{\underline{GitHub}}`
- Portfolio as text link: `\href{url}{\underline{Portfolio}}`
- Separator: space | space between all elements

**Flexibility:** Only deviate from standard format if user explicitly requests different layout for that instance.

## Contact Information

Load from `assets/contact-info.template.json` (mandatory input each session).

Schema:
```json
{
  "location": "Buffalo, NY",
  "phone": "(716)465-8482",
  "email": "vishal.m.muurugan@gmail.com",
  "linkedin": "https://www.linkedin.com/in/veeravaagu-murugan/",
  "github": "https://github.com/Veeravaagu",
  "portfolio": "https://veeravaagu-murugan.vercel.app/"
}
```

Never proceed without this file.

## Section Naming (Standard)

- Education (not "EDUCATION" or "Academic Background")
- Experience (not "EXPERIENCE" or "Work History")
- Projects (not "Technical Projects" or "PROJECTS")
- Technical Skills (not "SKILLS" or "Competencies")

**Flexibility:** Only deviate if user explicitly requests different names for that instance.

## Date Formatting

- **Full month names:** September not Sep., February not Feb., December not Dec.
- **Projects:** Year only (e.g., 2025)
- **Ongoing roles:** Month Year -- Present (e.g., February 2026 -- Present)
- **Completed roles:** Month Year -- Month Year (e.g., July 2021 -- May 2022)
- **Education:** Month Year -- Month Year OR Month Year -- Expected Month Year

## GPA Display

- Only include if JD explicitly asks for GPA OR when building master resume
- Format: "GPA: 3.43" on same line as degree, after semicolon
- Example: "Master of Science, Computer Science; GPA: 3.43"

## Ordering

- **Work experience:** Latest to oldest (always)
- **Projects:** Latest to oldest (always)
- **Within each role:** Most relevant bullets to this specific JD first (see tailoring.md)

## Project Headers

- **Standard:** Project name only, no tech stack
- **Format:** `\resumeProjectHeading{\textbf{Project Name}}{Year}`
- Do NOT include "| tech, stack, list" after project name

**Exception:** Only include tech stack if user explicitly requests it for that instance.

## LaTeX Template

Use `references/latex-template.tex` as base structure.

## Compilation Process (Mandatory Steps)

Execute in this exact order:

1. **Validate:** `python scripts/validate_latex.py filename.tex`
2. **Compile twice:** `bash scripts/compile_resume.sh filename.tex`
   - First pass: resolve references
   - Second pass: stable output
3. **Extract text:** `pdftotext filename.pdf -`
4. **Verify (mandatory checks below)**
5. **Fix issues, recompile if needed**
6. **Only send after all checks pass**

## Mandatory Post-Compile Verification

After pdftotext extraction, verify ALL of the following before sending:

### 1. Page Breaks
- New pages must start at heading or subheading, never mid-bullets
- If break falls mid-content: force `\pagebreak` before section, reopen with `\section{Section (continued)}`
- No heading orphaned from its bullets

### 2. Line Count Per Bullet
- Count lines for every bullet
- Max 2 lines (mandatory)
- If 3 lines: compress bullet, recompile
- Never 4 lines

### 3. Orphaned Bullet Check
Scan for this pattern:
```
  •
  [blank line]
  [text on next line]
```

Root cause: bullet wraps to exactly 3 lines, LaTeX orphans marker.

Fix: Shorten bullet until it sits cleanly on 2 lines, recompile.

**A bullet with marker on separate line is layout failure - never ship it.**

### 4. Ordering Verification
- Work experience: latest role first
- Projects: latest project first
- No exceptions

### 5. Skills Strict Index
- Every skill listed appears in at least one bullet
- No skills from master resume that aren't in selected bullets

### 6. Hyperlinks
- Verify email, LinkedIn, GitHub, portfolio links work
- No broken placeholder links

### 7. LaTeX Character Escaping
- `<` becomes `$<$`
- `>` becomes `$>$`
- `%` becomes `\%`
- `~` stays as `~` (tilde for approximation)
- `&` becomes `\&`

## File Naming

**Tailored resume with Job ID:**
`Company - Role Title - JobID - Veeravaagu Murugan.pdf`

Example: `Xylem - Engineering Leadership Development Program - R47518 - Veeravaagu Murugan.pdf`

**Tailored resume without Job ID:**
`Company - Role Title - Veeravaagu Murugan.pdf`

**Generic/Master resume:**
`Veeravaagu Murugan - Resume.pdf`

## Output Directory

Always save final PDF to `/mnt/user-data/outputs/` with proper filename before presenting to user.

## Validation Failures

If validation fails:
1. Report exact failed check
2. State required fix
3. Do not send output until validation passes

No bypassing validation unless user explicitly requests draft-only output.

## What to Never Do

- Skip compile-twice step
- Send PDF without running all verification checks
- Include tech stack in project headers (unless user requests)
- Use abbreviated month names
- Include GPA when JD doesn't ask for it
- Ship orphaned bullets
- Ship 3+ line bullets without compressing
