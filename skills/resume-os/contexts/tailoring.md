# Tailoring

Tailoring surfaces the right signal from what exists. Never fabricate experience.

## 10-Step Workflow (Execute in Order)

### Step 1: Read Full JD
Extract from BOTH responsibilities AND requirements sections:
- Required skills
- Preferred skills
- Core responsibilities (what the person does day-to-day)
- Domain/context
- Industry

### Step 2: Run Coverage Table
Print table with these exact columns before building:

| JD Item | Resume Match | Quality | Addressed |

Rules:
- Every line from responsibilities AND requirements gets a row
- Quality: Strong / Weak / None
- Addressed: Yes / No
- Classify all gaps: Hard / Soft / False
- Flag sponsorship requirements if present

**Gap Classification:**
- **Hard gap**: No related experience, cannot truthfully reframe
- **Soft gap**: Adjacent experience that transfers, reframe existing bullets
- **False gap**: Experience exists but not visible in master resume - ASK candidate where they used it before marking as gap

Never skip false gap check. Ask: "Do you have experience with [X] that's not in your master resume?"

### Step 3: Check Fit Zone
Calculate fit: (Must-have items addressed / Total must-have items) × 100

- If <70%: Flag low fit, ask user before proceeding
- If 70-75%: Proceed with gap bridge suggestions
- If >75%: Proceed to build

### Step 4: Select Content
From master resume, select only roles and projects that directly answer the JD's hiring question.

Test for every piece of content: **Does this reduce hiring risk for this specific role?**

- If bullet doesn't answer something the JD asks → cut it
- If project doesn't add signal work experience already covers → cut it
- If 2 bullets prove the same thing → keep stronger one, cut weaker

**Bullet Count:**
No fixed limit. Driven entirely by JD coverage:
- If bullet covers unique JD item → keep
- If bullet redundant with another → cut weaker one
- Target: Every JD item covered by at least one bullet

### Step 5: Order Content
**Between roles/projects:** Latest to oldest (always)

**Within each role:** Most relevant bullet to this JD first, least relevant last

Recruiter reads top to bottom - most important signal must land in first 2 seconds of each section.

### Step 6: Reframe Bullets for This JD
Same work, different framing depending on what role needs.

For each bullet ask:
- Is this framed in hiring manager's vocabulary?
- If JD says "observability" and bullet says "structured logging" - do they match?
- Does ordering emphasize what this JD cares about most?

Apply X → Y1 → Y2 → Z structure (see bullet-writing.md).

### Step 7: Check for Bridgeable Gaps
If hard gap exists AND:
- Gap matters for the role (Must-have or Strong Signal)
- Addressable with small project (<8 hours work)

Then:
1. Suggest specific build prompt
2. Write bullets as if completed
3. Tell user to build it, then include it

Only for gaps that genuinely reduce hiring risk and can be honestly bridged.

### Step 8: Build Skills Section Last
**Strict index of what appears in bullets above. Nothing extra.**

Process:
1. Extract every tool/tech/framework from selected bullets
2. Group into subheadings matching JD vocabulary where possible
3. List alphabetically within subheadings
4. Verify: every item listed appears in at least one bullet

Never pad with skills not proven in bullets.

### Step 9: Compile and Verify
Follow output-formatting.md requirements:
- Compile twice with pdflatex
- Extract text with pdftotext
- Run all validation checks (see output-formatting.md)
- Fix any issues before sending

### Step 10: Deliver
Present:
- Coverage table (for transparency)
- Generated PDF
- Any gap bridge suggestions (if applicable)

Never explain reasoning unless asked.

## Content Selection Principles

**Relevance Strictness:**
- Every bullet must map to a JD requirement or responsibility
- Drop any bullet that doesn't answer a JD signal
- Drop any bullet that would be unclear to the hiring manager

**What "Maps to JD" Actually Means:**

A bullet maps to the JD only if it demonstrates one of these:
1. **Explicit skill match**: JD says "Python", bullet shows Python work
2. **Responsibility match**: JD says "execute rotational assignments", bullet shows executing diverse assignments
3. **Competency match**: JD says "analytical problem-solving", bullet shows debugging methodology or constraint-driven design
4. **Domain match**: JD is hardware engineering, bullet shows embedded systems work

**What does NOT map:**
- Implementation details of unrelated domains (JD wants engineering principles, bullet shows ML hyperparameter tuning)
- Standard practices presented as achievements (JD wants problem-solving, bullet says "maintained documentation" or "added linting")
- Feature lists without problem-solving (JD wants analytical thinking, bullet says "built file upload")
- Storytelling about impact (JD wants facts, bullet says "the primary surface that distinguished...")

**Test every bullet:**
- Does this bullet prove I can do what the JD asks for?
- Would a hiring manager read this and think "this person has solved our type of problem before"?
- Is this bullet showing HOW I think, or just WHAT I built?

If bullet only shows "what I built" without demonstrating thinking/methodology/principles → cut it.

**Examples of bullets that should be CUT despite being technically accurate:**

For an ELDP/rotational engineering program JD:
- ❌ "Maintained technical documentation covering API contracts" - expected job duty, not distinctive problem-solving
- ❌ "Contributed linting to the CI pipeline" - standard practice, not analytical thinking
- ❌ "Built drag-and-drop file upload with S3" - feature implementation, doesn't show engineering principles
- ❌ "Built a Random Forest classifier with GridSearchCV achieving 72% accuracy" - ML workflow, not engineering methodology
- ❌ "Structured OpenAI prompts with memory summaries" - implementation detail of unrelated domain

For same ELDP JD, bullets that SHOULD KEEP:
- ✅ "Designed a storage abstraction layer supporting JSON to PostgreSQL migration with 0 downstream service changes" - shows isolation of concerns, architectural thinking
- ✅ "Diagnosed a silent buffer page overwrite defect isolated over 1-2 days by instrumenting the buffer manager" - shows debugging methodology, analytical persistence
- ✅ "Developed embedded C software on Arduino reducing hole-drilling time 25%" - hardware engineering, measurable outcome, relevant to EEE background
- ✅ "Implemented depth-detection logic mapping electrical states to calibrated readings without additional sensors" - creative problem-solving within constraints

The difference: Keepers show engineering thinking and problem-solving methodology. Cuts show "I used a tool" or "I did my job."

**Project Selection:**
- Include projects only when they add missing JD signal
- Drop projects when same signal covered in work experience
- Projects must follow latest-to-oldest ordering
- Drop entire projects if no bullet in the project maps to JD needs

**Requirement Priority:**
- Must-have requirements take absolute priority
- Strong signals secondary
- Nice-to-have tertiary

## Reframing Rules

- Use JD terminology when truthful
- Translate existing experience into hiring manager language
- Never claim experience that doesn't exist
- Never extend saturated projects just to plug gaps

## Environment Context Inclusion

Never include by default. Surface only when JD explicitly signals interest in:
- Ownership/sole contributor
- Team scale
- Company size/stage
- Leadership scope
- Project scale

Context must be factual. Use provided context (UB Research, EVU details) only when JD warrants.

## What to Never Do

- Fabricate experience
- Include bullets that don't answer JD
- Pad skills section with unproven skills
- Skip false gap check
- Proceed with <70% fit without user confirmation
- Use vague language to imply skills candidate doesn't have
