---
framework_version: 1.2.0
---

# CV Templates and Tailoring Guide

## Template: LaTeX moderncv (Banking Style)

All CVs use the moderncv LaTeX package with the "banking" style and the "blue" color scheme.

**Output file:** `cv/main_<company>_<role>.tex`
**Compile with:** **lualatex**
**Master reference:** `cv/main_example.tex`

### Compile command

```bash
cd cv && lualatex -interaction=nonstopmode main_<company>_<role>.tex
```

Expected output: `Output written on main_<company>_<role>.pdf (2 pages, ...)`.

## Profile Statement Templates

**For senior marketing leadership / director roles:**
> Marketing leader with 12+ years spanning top-tier agencies (Ogilvy, McCann) and in-house B2B roles, including building a regional marketing function from zero as a company's first dedicated marketing hire. Grew qualified pipeline 40% YoY and lead-to-opportunity conversion to 15% while managing six business lines across AMER and LatAm. Combines brand strategy rigor with hands-on demand gen, CRM architecture, and marketing automation. Uses AI tools (Cursor, Claude, N8N) to multiply output on a lean team.

**For demand generation / growth marketing roles:**
> Full-funnel demand generation leader who built Quantum's regional pipeline engine from scratch: CRM (Act-On, Freshmarketer), lifecycle email, paid search, events, and attribution dashboards. Delivered 4.5x qualified lead growth and 4.3x web traffic growth over four years. Agency-trained (Ogilvy, McCann) on integrated brand campaigns; in-house-trained on revenue accountability and sales alignment.

**For marketing operations / martech roles:**
> Marketing operations builder with 12+ years across agency and in-house environments. Architected CRM, automation, reporting, and campaign operations for a multi-country B2B business from zero. Experienced with Salesforce, Act-On, Freshmarketer, and HubSpot (working knowledge). Self-taught in AI workflow automation (Cursor, Claude, N8N) for reporting, lead routing, and content operations.

## Recommended Section Order (Marketing Leadership)

1. Profile statement / elevator pitch
2. Core competencies / Skills
3. Professional Experience (reverse chronological)
4. Education & Professional Development
5. Certifications (if space permits)
6. References

## Tailoring Notes for Sanjay

- **Lead with Quantum** for all Toronto senior marketing roles — it is the strongest North American proof point.
- **Agency experience** (Ogilvy, McCann) supports brand/GTM roles; keep 2–3 bullets max unless posting is brand-heavy.
- **India roles** can be condensed to 2 bullets each for non-agency postings; expand for brand/creative leadership roles.
- **AI/automation** — mention when posting values innovation, martech, or lean teams; reference Claude by name per workspace rules.
- **Metrics to rotate by posting:** 40% YoY pipeline growth, 15% lead-to-opportunity conversion, 4.5x qualified leads, 4.3x web traffic, 125% sales target at Staples, 10% market share (Ogilvy), 30% market share (Marshmallow).
- **Staples** — useful for Canadian market context and SMB selling; one bullet unless posting emphasizes SMB/retail marketing.

For full structural rules, page budget, ATS checks, and compile-and-inspect loop, see the framework sections below (unchanged from upstream).

## Template: LaTeX moderncv (Banking Style) — Structure Reference

```latex
\documentclass[11pt,a4paper,sans]{moderncv}
\moderncvstyle{banking}
\moderncvcolor{blue}
% ... preamble overrides, personal data ...
\begin{document}
\makecvtitle
% 1. Profile statement
% 2. Core competencies
% 3. Professional experience
% 4. Education
% 5. References
\end{document}
```

## Page Budget - Hard 2-Page Limit

| Section | Max budget |
|---------|-----------|
| Profile statement | 3-4 lines |
| Skills | 5 items, each 1-2 lines |
| Quantum (most recent) | 4-5 bullets |
| Staples + Ogilvy | 2-3 bullets each |
| Older agency roles | 1-2 bullets each (or combine) |
| Education | 3-4 entries |
| References | "Available upon request." |

## Relevance-weighted cutting

Cut by signal to the posting, not by section. Quantum bullets hitting posting keywords stay; older agency bullets that don't map to the role get cut first.

## ATS Parseability

After compile, run `pdftotext -layout` and verify contact details, reading order, and posting keywords. Prefer posting's exact terms over synonyms when truthfully applicable.
