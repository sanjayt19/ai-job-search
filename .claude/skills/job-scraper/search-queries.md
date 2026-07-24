# Search Queries for Job Scraper

## Installed portal CLIs (primary for `/scrape`)

`/scrape` discovers every portal skill under `.agents/skills/*/SKILL.md` and runs its CLI first. Primary sources for Sanjay's search:

- **linkedin-search** — `bun run .agents/skills/linkedin-search/cli/src/cli.ts search -l "Toronto, Ontario, Canada" -q "<query>" --jobage 14`
- **freehire-search** — secondary; tech-focused corpus, may surface some marketing roles at tech companies

The `site:` query templates below are the **WebSearch fallback**.

## Search Sites

Primary:
- **linkedin.com/jobs** — primary source for Toronto senior marketing (also covered by `linkedin-search` CLI)
- **indeed.ca** — WebSearch fallback until `/add-portal` scaffolds a CLI
- **eluta.ca** — Canadian job aggregator (WebSearch fallback)

Secondary (company career pages via Google):
- Direct `site:` searches for target companies in Toronto/GTA

## Query Categories

### Priority 1: Senior Marketing Leadership (Toronto)

```
site:linkedin.com/jobs "Senior Marketing Manager" Toronto Canada
site:linkedin.com/jobs "Director of Marketing" Toronto Canada
site:linkedin.com/jobs "Head of Marketing" Toronto Canada
site:indeed.ca "Senior Marketing Manager" Toronto
site:indeed.ca "Director Marketing" Toronto
site:eluta.ca "Senior Marketing Manager" Toronto
```

LinkedIn CLI equivalents:
```
-q "senior marketing manager" -l "Toronto, Ontario, Canada"
-q "director of marketing" -l "Toronto, Ontario, Canada"
-q "head of marketing" -l "Toronto, Ontario, Canada"
```

### Priority 2: Demand Gen & Growth Marketing

```
site:linkedin.com/jobs "Demand Generation Manager" Toronto Canada
site:linkedin.com/jobs "Growth Marketing Manager" Toronto Canada
site:linkedin.com/jobs "Marketing Operations" Toronto Canada
site:indeed.ca "demand generation" marketing Toronto
site:linkedin.com/jobs "revenue marketing" Toronto Canada
```

LinkedIn CLI equivalents:
```
-q "demand generation manager" -l "Toronto, Ontario, Canada"
-q "growth marketing manager" -l "Toronto, Ontario, Canada"
-q "marketing operations manager" -l "Toronto, Ontario, Canada"
```

### Priority 3: Adjacent Senior Roles

```
site:linkedin.com/jobs "Product Marketing Manager" senior Toronto Canada
site:linkedin.com/jobs "B2B Marketing Manager" Toronto Canada
site:linkedin.com/jobs "Field Marketing Manager" Toronto Canada
site:indeed.ca "VP Marketing" Toronto
```

LinkedIn CLI equivalents:
```
-q "senior product marketing manager" -l "Toronto, Ontario, Canada"
-q "B2B marketing manager" -l "Toronto, Ontario, Canada"
```

### Priority 4: Broader Net (GTA + Remote)

```
site:linkedin.com/jobs "Senior Marketing Manager" "Greater Toronto Area"
site:linkedin.com/jobs "Director of Marketing" remote
site:linkedin.com/jobs "Senior Marketing Manager" remote
site:indeed.ca "marketing director" Mississauga OR Markham OR Vaughan
```

LinkedIn CLI equivalents:
```
-q "senior marketing manager" -l "Toronto, Ontario, Canada" --remote hybrid
-q "director of marketing" -l "Remote" --remote remote
-q "head of marketing" -l "Remote" --remote remote
```

**Employer filter (post-search):** Exclude agency, consultancy, and marketing-services employers — in-house only. Veto in `/rank` if company type is unclear, flag for review.

## Location Filter

When evaluating results, verify the job location is within reasonable commute distance:

- **Ideal:** Toronto (downtown, midtown, east/west end); hybrid or onsite
- **Acceptable:** GTA — Mississauga, Markham, Vaughan, Brampton, Oakville, Burlington, Richmond Hill
- **Acceptable:** Fully remote (global — no geographic restriction)
- **Borderline:** Hamilton, Kitchener-Waterloo (~1 hr+ commute) for onsite/hybrid only
- **Too far / FAIL:** Requires onsite relocation outside GTA when role is not fully remote

**Compensation filter:** Minimum base $110,000 CAD. Flag or exclude postings below this threshold.

Remote globally: PASS. Hybrid/onsite in GTA: PASS.

## Date Filter

Only include jobs posted within the last **3 days** by default (competitive senior roles fill quickly). Widen to 7 days only when a run returns too few results, or when the user asks for a broader net. If a posting date cannot be determined, include it but flag as "date unknown".

LinkedIn CLI: `--jobage 1` or `--jobage 3` by default (not 14). freehire CLI: `--jobage 3`.

## Adapting Queries

- `/scrape senior marketing` → Priority 1 + 2 queries
- `/scrape product marketing` → Priority 3 product marketing queries
- `/scrape broad` → all categories

Consider `/add-portal` for indeed.ca to automate Canada's largest general job board.
