---
framework_version: 1.0.0
---

# Agent Guidelines: AI Job Search

This workspace is structured to manage job search activities, scraper tools, CVs, cover letters, and interview preparation.

## Thin-Pointer Design (Single Source of Truth)

To prevent duplication and configuration drift across different AI agent frameworks (Claude Code, Google Antigravity, Codex, Cursor, Gemini CLI, etc.), this workspace uses a unified thin-pointer design. All agent runtimes should load the canonical specifications and candidate profiles from the files and directories below:

1. **Personal Candidate Profile:**
   - The candidate profile, contact details, education, and target preferences are defined in [CLAUDE.md](CLAUDE.md) and the individual profile methodology files under [.claude/skills/job-application-assistant/](.claude/skills/job-application-assistant/) (specifically `01-*.md` etc.).
2. **Canonical Workflow Specifications:**
   - The step-by-step instructions and triggers for tasks (setup, scrape, rank, apply, upskill, interview) are defined in the [.claude/](.claude/) directory (specifically under `.claude/skills/` and `.claude/commands/`).
   - Do not duplicate these rules or specifications. Treat `.claude/` files as the single source of truth.
3. **Portal Search Skills:**
   - Job-portal search CLIs live under [.agents/skills/](.agents/skills/) in the portable Agent Skills format (with a `SKILL.md` per portal). Codex and Antigravity discover these automatically; the `/scrape` workflow in [.claude/skills/job-scraper/](.claude/skills/job-scraper/) orchestrates them.

## Cursor Cloud specific instructions

There is no long-running server. "Running the product" means: Bun/TypeScript portal CLIs under `.agents/skills/*/cli`, LaTeX document compilation, and Python tools. Standard commands live in `README.md`, `SETUP.md`, `CONTRIBUTING.md`, `.github/workflows/ci.yml`, and each CLI's `package.json`; consult those rather than duplicating them.

Environment already provisioned by the update script + VM snapshot:
- **Bun** is installed (`~/.bun/bin`, on `PATH` via `~/.bashrc`); the update script runs `bun install` in every CLI. Bun tests/typechecks are network-free (fixture/mock only).
- **LaTeX** is provided by **TinyTeX** (TeX Live 2026) at `~/.TinyTeX/bin/x86_64-linux` (on `PATH` via `~/.bashrc`), not the Debian `texlive` packages. This matters: the Debian `texlive` (2023) ships `moderncv` v2.3.1, which lacks `\firstnamestyle`/`\lastnamestyle` and makes `cv/main_example.tex` fail — the templates require a current `moderncv`, so keep TinyTeX first on `PATH`. `pdftotext` (poppler) is also installed for the ATS/`verify_pdf.py` check.

Non-obvious caveats:
- The CV must be compiled with `lualatex` and the cover letter with `xelatex` (see `SETUP.md`); run each **twice** so page references settle before asserting page counts. `tools/verify_pdf.py` enforces the exact page counts (CV = 2, cover letter = 1) and placeholder text.
- Live portal CLIs need outbound network. `linkedin-search` is personal-use-only per its ToS and is deliberately never automated in CI — prefer `freehire-search` (public aggregator API) or `jobnet-search` (Danish government JSON API) for live end-to-end checks.
- `salary_lookup.py` and `/apply`'s salary step are no-ops unless a (gitignored) `salary_data.json` exists — its absence is expected, not an error.
