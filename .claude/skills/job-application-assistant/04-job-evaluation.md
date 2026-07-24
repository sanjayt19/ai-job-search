---
framework_version: 1.0.0
---

# Job Evaluation Framework

## Scoring Dimensions

Evaluate each job posting against these five dimensions:

### 1. Technical Skills Match (0-100)
How well do the required/preferred skills align with the candidate's capabilities?

| Score | Meaning |
|-------|---------|
| 80-100 | Core requirements are primary skills |
| 60-79 | Most requirements match, 1-2 gaps that are learnable |
| 40-59 | Partial match, significant upskilling needed |
| 0-39 | Fundamental mismatch |

**Strong match areas:** Demand generation, full-funnel marketing, multi-channel campaigns, CRM/marketing automation (Salesforce, Act-On, Freshmarketer), paid media/Google Ads, email and content marketing, GTM planning, event/trade show marketing, budget and vendor management, attribution and reporting, stakeholder management, team leadership (small teams), B2B marketing, brand strategy and integrated campaigns
**Moderate match areas:** HubSpot (working knowledge), product marketing, SEO (practiced at Quantum), programmatic advertising, ABM, enterprise SaaS-specific motions
**Weak match areas:** Pure consumer/retail brand marketing (no recent in-house CPG), deep marketing analytics engineering, formal people management at director+ scale (10+ reports), regulated-industry compliance marketing (pharma/finance) without adjacent bridge

### 2. Experience Match (0-100)
Does work history align with what they're looking for?

| Score | Meaning |
|-------|---------|
| 80-100 | Direct experience in the same domain and role type |
| 60-79 | Related experience, transferable skills clear |
| 40-59 | Adjacent experience, would need to make the case |
| 0-39 | Unrelated experience |

**Strong:** Senior marketing manager / director-level B2B demand gen, marketing operations, full-funnel growth, agency-to-in-house transition, building marketing from zero, multi-brand portfolio marketing, North American B2B (Quantum, Staples)
**Moderate:** Product marketing, growth marketing, brand marketing (strong agency background, less recent pure brand in-house), SaaS-specific GTM
**Entry-level:** N/A — 12+ years experience; junior or coordinator roles are overqualified

### 3. Behavioral/Culture Fit (0-100)
Does the role and company culture match the behavioral profile?

| Score | Meaning |
|-------|---------|
| 80-100 | Culture strongly matches behavioral preferences |
| 60-79 | Mixed signals but mostly compatible |
| 40-59 | Some friction areas |
| 0-39 | Significant culture mismatch |

**Red flags to research:** Marketing siloed from sales with no revenue accountability, pure maintenance role with no build mandate, heavy bureaucracy, toxic Glassdoor patterns, leadership turnover in marketing, "brand only" roles with no funnel metrics.

### 4. Location & Logistics (Pass/Fail + Notes)
- Toronto or GTA (Mississauga, Markham, Vaughan, Brampton, Oakville): **PASS**
- Hybrid with occasional Toronto office: **PASS**
- Fully remote within Canada: **PASS** (flag for user preference)
- Requires relocation outside GTA/Canada: **FAIL**
- Frequent international travel (>25%): **FLAG**

### 5. Career Alignment & Motivation (0-100)
Does this role advance career goals and contain tasks that energize?

| Score | Meaning |
|-------|---------|
| 80-100 | Strongly aligned with career direction, clear growth path |
| 60-79 | Good role but only partially aligned with long-term goals |
| 40-59 | Decent job but doesn't build toward career goals |
| 0-39 | Dead end or backwards step |

**Career goals:**
- Senior marketing leadership in Toronto (Senior Marketing Manager, Director of Marketing, Head of Marketing, VP Marketing at right-sized company)
- Roles combining strategy, demand gen, and marketing operations — not pure brand or pure ops
- B2B companies (SaaS, tech, professional services) where full-funnel ownership is valued
- Environments that reward building systems and using modern tools (including AI) to multiply impact

**Motivation filter:**
- Tasks that energize: Building pipeline engines, designing CRM/automation workflows, running integrated campaigns, aligning marketing with sales, coaching small teams, vendor strategy, event marketing, using AI to automate repetitive work
- Tasks that drain: Pure admin with no strategic input, maintaining legacy systems with no improvement mandate, roles with no connection to revenue outcomes
- Non-task factors: Autonomy, cross-functional access, modern martech stack, growth-stage company with room to build

**Life situation alignment:**
- **Security:** Currently employed; selective about moves — target roles should represent clear step up or better fit
- **Flexibility:** Toronto-based; hybrid acceptable — confirm per role
- **Professional development:** Interested in AI-augmented marketing leadership; wants roles where innovation is valued

### 6. Salary Benchmark (Optional)

If the salary lookup tool is configured (`salary_data.json` exists), look up the company:
```
python salary_lookup.py "<Company Name>" --json
```

If a city is known from the posting, add `--city "Toronto"` to narrow results.

If the salary tool is not configured, skip this section.

## Output Format

Present the evaluation as:

```
## Job Fit Evaluation: [Role] at [Company]

| Dimension | Score | Notes |
|-----------|-------|-------|
| Technical Skills | XX/100 | [brief note] |
| Experience Match | XX/100 | [brief note] |
| Behavioral Fit | XX/100 | [brief note] |
| Location | PASS/FAIL | [brief note] |
| Career Alignment | XX/100 | [brief note] |

**Overall Score: XX/100** (weighted average of scored dimensions)

### Verdict: [Strong Fit / Good Fit / Moderate Fit / Weak Fit / Poor Fit]

### Key Strengths for This Role
- [bullet points]

### Gaps to Address
- [bullet points]

### Recommendation
[1-2 sentences: apply/skip/apply with caveats]

### Company Research Checklist
- [ ] Checked company website (mission, values, recent news)
- [ ] Checked review sites (Glassdoor, Indeed, etc.)
- [ ] Checked LinkedIn for team size, recent hires, connections
- [ ] Checked media for restructuring, growth, or workplace issues
- [ ] Identified network contacts who may know the team/manager
```

## Weighting
- Technical Skills: 30%
- Experience Match: 25%
- Behavioral Fit: 15%
- Career Alignment: 30%

(Location is pass/fail, not weighted)

## Thresholds
- **Strong Fit** (75+): Definitely apply, tailor everything
- **Good Fit** (60-74): Apply, address gaps in cover letter
- **Moderate Fit** (45-59): Consider carefully, discuss with user
- **Weak Fit** (30-44): Probably skip unless strategic reasons
- **Poor Fit** (<30): Skip

## Pre-Application: Call the Employer (Best Practice)

Before writing the application, consider whether the candidate should call the contact person listed in the posting. **Only call if there are substantive questions** - never call just to "be remembered."

### When to Suggest Calling
- The posting has unclear or ambiguous requirements
- It's unclear which competencies are essential vs. nice-to-have
- The role description is vague about day-to-day tasks
- There's a named contact person who invites questions

### Good Questions to Ask
- "What are the primary challenges in this role?"
- "How is time typically divided across the listed responsibilities?"
- "Which competencies are most critical for success in this position?"
- "What does success look like in the first 6-12 months?"

### Rules for the Call
- Prepare a 30-second "elevator pitch" about your background in case they ask
- The call's purpose is **gathering information**, not delivering a pitch
- Take notes - use what you learn to tailor the application
- Reference the conversation naturally in the cover letter ("After speaking with [name], I was especially drawn to...")
