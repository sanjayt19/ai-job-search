#!/usr/bin/env python3
"""Export structured CV/cover letter content to editable Word documents."""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor


def add_heading(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)


def add_bullet(doc: Document, text: str, bold_prefix: str | None = None) -> None:
    p = doc.add_paragraph(style="List Bullet")
    if bold_prefix:
        run = p.add_run(bold_prefix)
        run.bold = True
        p.add_run(text)
    else:
        p.add_run(text)


def add_job(
    doc: Document,
    dates: str,
    title: str,
    company: str,
    location: str,
    bullets: list[str],
) -> None:
    p = doc.add_paragraph()
    title_run = p.add_run(f"{title} — {company}")
    title_run.bold = True
    title_run.font.size = Pt(11)
    meta = p.add_run(f"\n{dates} | {location}")
    meta.italic = True
    meta.font.size = Pt(10)
    p.paragraph_format.space_after = Pt(2)

    for bullet in bullets:
        bp = doc.add_paragraph(style="List Bullet")
        bp.add_run(bullet)


def build_header(doc: Document, name: str, contact_lines: list[str]) -> None:
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run(name)
    run.bold = True
    run.font.size = Pt(22)
    run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact_run = contact.add_run(" | ".join(contact_lines))
    contact_run.font.size = Pt(10)
    contact.paragraph_format.space_after = Pt(8)


def add_summary(doc: Document, text: str) -> None:
    p = doc.add_paragraph(text)
    p.paragraph_format.space_after = Pt(8)
    for run in p.runs:
        run.font.size = Pt(10.5)


def export_master_cv(path: Path) -> None:
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.7)
        section.bottom_margin = Inches(0.7)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    build_header(
        doc,
        "Sanjay Trivedi",
        [
            "Toronto, ON, Canada",
            "416-302-3547",
            "strivedi07@gmail.com",
            "linkedin.com/in/santrivedi",
        ],
    )

    add_summary(
        doc,
        "Marketing leader with 12+ years spanning top-tier agencies (Ogilvy, McCann) and "
        "in-house B2B roles, including building a regional marketing function from zero as a "
        "company's first dedicated marketing hire. Grew qualified pipeline 40% year over year "
        "and lead-to-opportunity conversion to 15% while managing six business lines across AMER "
        "and LatAm. Combines brand strategy rigor with hands-on demand gen, CRM architecture, "
        "and marketing automation. Uses AI tools such as Cursor, Claude, and N8N to multiply "
        "output on a lean team.",
    )

    add_heading(doc, "Core Competencies")
    competencies = [
        ("Demand Generation & Full-Funnel Marketing: ", "Multi-channel campaigns, lifecycle programs, paid search, email nurture, events, pipeline and attribution tracking"),
        ("Marketing Operations & Martech: ", "CRM architecture (Salesforce, Act-On, Freshmarketer), automation workflows, reporting dashboards, HubSpot (working knowledge)"),
        ("Brand Strategy & GTM: ", "Integrated campaigns, product launches, multi-brand portfolio marketing, agency-trained creative and production oversight"),
        ("Leadership & Stakeholder Management: ", "Team coaching, vendor and agency management, sales and product alignment, cross-functional revenue marketing"),
        ("AI & Automation: ", "Self-taught workflow design with Cursor, Claude, and N8N for reporting, lead routing, and content operations"),
    ]
    for prefix, rest in competencies:
        add_bullet(doc, rest, prefix)

    add_heading(doc, "Professional Experience")
    add_job(
        doc,
        "2020–Present",
        "Marketing Manager, AMER & LatAm",
        "Quantum Lifecycle Partners",
        "Toronto, ON",
        [
            "Hired as first dedicated marketer; built regional marketing function from zero across six business lines and multiple countries",
            "Grew qualified sales pipeline 40% YoY; 4.5x qualified leads and 4.3x web traffic over four years; 15% lead-to-opportunity conversion",
            "Built CRM, campaign calendars, lifecycle automation, email programs, paid media, and attribution dashboards (Act-On, Freshmarketer)",
            "Planned trade shows and events end to end; sourced, negotiated, and managed marketing vendors and agencies",
            "Partnered with Sales, SDR, and Product on buyer journey; managed 1 direct and 2 indirect reports across time zones",
        ],
    )
    add_job(
        doc,
        "2019–2020",
        "Inside Sales, Print & Marketing Services",
        "Staples Canada",
        "Mississauga, ON",
        [
            "Exceeded revenue targets by 125%; sole team member managing national Back-to-School 2020 marketing campaign",
            "Consultative selling and SMB marketing advisory for print and marketing services contracts",
        ],
    )
    add_job(
        doc,
        "2018–2019",
        "Account Director",
        "Ogilvy & Mather",
        "India",
        [
            "Launched two cement brands from positioning through market; directed integrated TV, print, and outdoor campaigns",
            "Managed team of 2–3; increased client market share by ~10%",
        ],
    )
    add_job(
        doc,
        "2016–2018",
        "Account Supervisor",
        "McCann Worldgroup",
        "India",
        [
            "Led Reliance Jio nationwide telecom launch and four men's personal care product launches across regional languages",
            "Directed end-to-end TV, print, and outdoor production; managed cross-functional agency teams on time and budget",
        ],
    )
    add_job(
        doc,
        "2013–2016",
        "Senior Account Manager",
        "Marshmallow",
        "India",
        [
            "Account lead on healthcare, hospitality, and CPG brands; rebranding campaigns contributing to 30% market share gains",
        ],
    )
    add_job(
        doc,
        "2011–2013",
        "Account Executive",
        "MSLGROUP",
        "India",
        [
            "Integrated campaigns for hospitality and healthcare clients; market research and pre-opening brand activities",
        ],
    )

    add_heading(doc, "Education & Professional Development")
    for line in [
        "Certificate, Digital Marketing — York University, Toronto, ON (2021–2022)",
        "MBA, Marketing & Finance — Devi Ahilya Vishwavidyalaya, India (2009–2011)",
        "Bridging Program, Sales & Marketing Connections — Humber College, Toronto, ON (2019)",
    ]:
        add_bullet(doc, line)

    add_heading(doc, "Certifications")
    add_bullet(
        doc,
        "Google Analytics Essential Training; Growth Hacking Foundations; Digital Marketing & Product Marketing certifications",
    )

    add_heading(doc, "Languages")
    add_bullet(doc, "English (full professional), Hindi (native), Gujarati (native)")

    add_heading(doc, "References")
    add_bullet(doc, "Available upon request.")

    doc.save(path)


def export_wealthsimple_cv(path: Path) -> None:
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.7)
        section.bottom_margin = Inches(0.7)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    build_header(
        doc,
        "Sanjay Trivedi",
        [
            "Toronto, ON, Canada",
            "416-302-3547",
            "strivedi07@gmail.com",
            "linkedin.com/in/santrivedi",
        ],
    )

    add_summary(
        doc,
        "B2B demand generation leader with 12+ years across agency brand strategy (Ogilvy, McCann) "
        "and in-house pipeline ownership in Toronto. Built Quantum's regional marketing function from "
        "zero: CRM, lifecycle programs, Google Ads, and attribution across six business lines. Grew "
        "qualified pipeline 40% year over year with 15% lead-to-opportunity conversion. Partners "
        "closely with Sales on ICPs, scoring, routing, and pipeline reviews. Uses Cursor, Claude "
        "Code, and N8N to scale output on a lean team.",
    )

    add_heading(doc, "Core Competencies")
    competencies = [
        ("B2B Demand Generation: ", "Multi-channel programs across Google Ads, lifecycle email, events, and organic content with focus on lead quality and pipeline impact"),
        ("Segmentation & Targeting: ", "Segment-specific campaigns across six SMB and mid-market business lines with distinct ICPs, positioning, and channel calendars"),
        ("Sales Alignment: ", "ICP definition, lead scoring, routing, MQL-to-SQL handoffs, and pipeline reviews with Sales and SDR teams"),
        ("Paid Media & Analytics: ", "Google Ads budget ownership (primary paid channel); funnel dashboards, cost-per-lead tracking, and data-driven channel mix optimization"),
        ("Marketing Operations: ", "CRM and marketing automation (Salesforce, Act-On, Freshmarketer); reporting from first touch through closed-won"),
        ("AI-Augmented Execution: ", "Workflow automation with Cursor, Claude Code, and N8N for enrichment, reporting, and campaign production"),
    ]
    for prefix, rest in competencies:
        add_bullet(doc, rest, prefix)

    add_heading(doc, "Professional Experience")
    add_job(
        doc,
        "2020–Present",
        "Marketing Manager, AMER & LatAm",
        "Quantum Lifecycle Partners",
        "Toronto, ON",
        [
            "Hired as first dedicated marketer; built B2B demand generation function from zero across six business lines serving SMB and enterprise buyers",
            "Grew qualified sales pipeline 40% YoY; tracked leads from 456 to 2,000+ per year (4.5x); web traffic 4.3x over four years; 15% lead-to-opportunity conversion with full-funnel visibility",
            "Owned Google Ads, lifecycle nurture, email programs, and event marketing; optimized for lead quality and downstream SQL outcomes, not volume alone",
            "Partnered with Sales, SDR, and Product on ICPs, lead definitions, scoring models, routing rules, and recurring pipeline review cadence",
            "Built CRM architecture, campaign calendars, and attribution dashboards (Salesforce, Act-On, Freshmarketer); shifted spend toward channels that converted",
            "Managed one direct report and outside vendors; embedded AI tools into reporting, enrichment, and content workflows",
        ],
    )
    add_job(
        doc,
        "2019–2020",
        "Inside Sales, Print & Marketing Services",
        "Staples Canada",
        "Mississauga, ON",
        [
            "Converted inbound SMB leads to marketing services contracts at 125% of target; led national Back-to-School campaign as sole marketing lead",
        ],
    )
    add_job(
        doc,
        "2018–2019",
        "Account Director",
        "Ogilvy & Mather",
        "India",
        [
            "Launched two B2B cement brands; directed integrated campaigns and grew client market share by ~10%",
        ],
    )
    add_job(
        doc,
        "2016–2018",
        "Account Supervisor",
        "McCann Worldgroup",
        "India",
        [
            "Led nationwide telecom and CPG launches; managed cross-functional teams on time and within budget",
        ],
    )

    add_heading(doc, "Education & Professional Development")
    for line in [
        "Certificate, Digital Marketing — York University, Toronto, ON (2021–2022)",
        "MBA, Marketing & Finance — Devi Ahilya Vishwavidyalaya, India (2009–2011)",
    ]:
        add_bullet(doc, line)

    add_heading(doc, "Certifications")
    add_bullet(
        doc,
        "Google Analytics Essential Training; Growth Hacking Foundations; Digital Marketing & Product Marketing",
    )

    add_heading(doc, "References")
    add_bullet(doc, "Available upon request.")

    doc.save(path)


def export_wealthsimple_cover_letter(path: Path) -> None:
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    build_header(
        doc,
        "Sanjay Trivedi",
        [
            "strivedi07@gmail.com",
            "416-302-3547",
            "linkedin.com/in/santrivedi",
        ],
    )

    paragraphs = [
        "Dear Hiring Manager,",
        "",
        "I am writing about the Senior Manager, Demand Generation role for Wealthsimple Business. I build demand engines from zero and stay close enough to the funnel to make them convert. That is what drew me to this role.",
        "",
        "Wealthsimple Business is at the stage where that ownership matters. You have a product Canadian business owners are choosing for a reason: no monthly fees, interest on deposits, and a modern alternative to the big banks. The posting describes an early B2B function that needs a clear owner to scale lead quality across segments. That is the work I have already done once.",
        "",
        "For the last four years I have been the first dedicated marketer for Quantum Lifecycle Partners across Canada and Latin America. There was no CRM, no scoring model, and no demand playbook when I started. I built the systems, ran Google Ads and lifecycle programs across six business lines, and partnered with Sales on pipeline reviews, routing, and lead definitions so marketing numbers were trusted in forecast conversations. Tracked leads grew from 456 to more than 2,000 a year, and qualified pipeline grew 40 percent year over year with 15 percent lead-to-opportunity conversion.",
    ]

    for text in paragraphs:
        if text == "":
            doc.add_paragraph()
            continue
        p = doc.add_paragraph(text)
        for run in p.runs:
            run.font.size = Pt(11)

    bullets = [
        ("B2B demand gen: ", "Owned multi-channel programs (Google Ads, lifecycle, events) optimized for SQL outcomes across SMB and mid-market segments"),
        ("Sales partnership: ", "Aligned on ICPs, scoring, and handoffs; built reporting from first touch through closed-won"),
        ("AI in the workflow: ", "Use Cursor, N8N, and Claude Code to automate reporting and enrichment; paid depth is in Google Ads today, with the same CPL discipline I would bring to Meta and LinkedIn as you scale B2B channels"),
    ]
    for prefix, rest in bullets:
        add_bullet(doc, rest, prefix)

    closing = doc.add_paragraph(
        "My Staples stint gave me a practical read on SMB owners evaluating marketing offers, which maps to how Wealthsimple Business wins against incumbent banks. If any of the above sounds like the kind of person you are looking for, I would love to talk. Thank you for taking the time to read this."
    )
    for run in closing.runs:
        run.font.size = Pt(11)

    doc.add_paragraph()
    signoff = doc.add_paragraph("Best,")
    signoff.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    name = doc.add_paragraph("Sanjay Trivedi")
    name.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for p in (signoff, name):
        for run in p.runs:
            run.font.size = Pt(11)

    doc.save(path)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    export_dir = root / "exports" / "word"
    export_dir.mkdir(parents=True, exist_ok=True)

    docs = {
        "Sanjay_Trivedi_Master_Resume.docx": export_master_cv,
        "Sanjay_Trivedi_Wealthsimple_Senior_Manager_Demand_Generation_CV.docx": export_wealthsimple_cv,
        "Sanjay_Trivedi_Wealthsimple_Senior_Manager_Demand_Generation_Cover_Letter.docx": export_wealthsimple_cover_letter,
    }

    for filename, builder in docs.items():
        out = export_dir / filename
        builder(out)
        print(f"Wrote {out}")

    # Mirror into documents/ for local workspace use (gitignored but handy locally)
    docs_cv = root / "documents" / "cv"
    docs_app = root / "documents" / "applications" / "wealthsimple_senior_manager_demand_generation"
    docs_cv.mkdir(parents=True, exist_ok=True)
    docs_app.mkdir(parents=True, exist_ok=True)

    export_master_cv(docs_cv / "Sanjay_Trivedi_Master_Resume.docx")
    export_wealthsimple_cv(docs_app / "Sanjay_Trivedi_CV.docx")
    export_wealthsimple_cover_letter(docs_app / "Sanjay_Trivedi_Cover_Letter.docx")
    print("Mirrored copies to documents/")


if __name__ == "__main__":
    main()
