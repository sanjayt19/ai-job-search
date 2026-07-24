#!/usr/bin/env python3
"""Return the next batch of target companies for career-page scanning.

Reads job_scraper/target_companies.csv and rotates through the list using
job_scraper/company_scan_state.json so each /scrape run checks a fresh slice.

Usage:
  python3 tools/company_scan_batch.py
  python3 tools/company_scan_batch.py --batch-size 40 --json
  python3 tools/company_scan_batch.py --reset
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "job_scraper" / "target_companies.csv"
STATE_PATH = ROOT / "job_scraper" / "company_scan_state.json"
DEFAULT_BATCH = 50


def extract_domain(url: str) -> str | None:
    if not url or not url.strip():
        return None
    raw = url.strip()
    if not raw.startswith(("http://", "https://")):
        raw = "https://" + raw
    try:
        host = urlparse(raw).netloc.lower()
    except Exception:
        return None
    if host.startswith("www."):
        host = host[4:]
    return host or None


def load_companies() -> list[dict]:
    if not CSV_PATH.exists():
        return []
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = []
    for row in rows:
        website = (row.get("company_website") or "").strip()
        domain = extract_domain(website)
        out.append(
            {
                "company_name": (row.get("company_name") or "").strip(),
                "company_website": website,
                "domain": domain,
                "company_industry": (row.get("company_industry") or "").strip(),
                "company_city": (row.get("company_city") or "").strip(),
                "company_linkedin": (row.get("company_linkedin") or "").strip(),
            }
        )
    return out


def load_state() -> dict:
    if STATE_PATH.exists():
        try:
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {"offset": 0, "total_runs": 0}


def save_state(state: dict) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def career_search_queries(company: dict, role_terms: list[str]) -> list[str]:
    """Build WebSearch queries for a company's career pages."""
    domain = company.get("domain")
    name = company.get("company_name", "")
    queries = []
    if domain:
        for term in role_terms:
            queries.append(f'site:{domain} "{term}"')
            queries.append(f'site:{domain} {term} careers')
    queries.append(f'"{name}" senior marketing manager careers Toronto')
    return queries


def main() -> int:
    parser = argparse.ArgumentParser(description="Next target-company batch for /scrape")
    parser.add_argument("--batch-size", type=int, default=DEFAULT_BATCH)
    parser.add_argument("--json", action="store_true", help="Emit JSON")
    parser.add_argument("--reset", action="store_true", help="Reset rotation offset to 0")
    parser.add_argument(
        "--role-terms",
        default="senior marketing manager,director marketing,head of marketing,demand generation",
        help="Comma-separated role terms for suggested site: queries",
    )
    args = parser.parse_args()

    companies = load_companies()
    if not companies:
        payload = {"error": f"No companies found at {CSV_PATH}", "companies": []}
        print(json.dumps(payload, indent=2))
        return 1

    state = load_state()
    if args.reset:
        state = {"offset": 0, "total_runs": 0}
        save_state(state)
        if args.json:
            print(json.dumps({"reset": True, "offset": 0}, indent=2))
        else:
            print("Company scan rotation reset to offset 0.")
        return 0

    offset = int(state.get("offset", 0)) % len(companies)
    batch_size = max(1, min(args.batch_size, len(companies)))
    batch: list[dict] = []
    for i in range(batch_size):
        idx = (offset + i) % len(companies)
        c = dict(companies[idx])
        c["list_index"] = idx
        terms = [t.strip() for t in args.role_terms.split(",") if t.strip()]
        c["suggested_queries"] = career_search_queries(c, terms)
        batch.append(c)

    new_offset = (offset + batch_size) % len(companies)
    state["offset"] = new_offset
    state["total_runs"] = int(state.get("total_runs", 0)) + 1
    state["last_batch_size"] = batch_size
    state["total_companies"] = len(companies)
    save_state(state)

    payload = {
        "meta": {
            "total_companies": len(companies),
            "batch_size": batch_size,
            "start_index": offset,
            "next_offset": new_offset,
            "run_number": state["total_runs"],
            "csv_path": str(CSV_PATH),
        },
        "companies": batch,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Batch {state['total_runs']}: {batch_size} companies (index {offset}–{(offset + batch_size - 1) % len(companies)})")
        for c in batch:
            dom = c.get("domain") or "no-domain"
            print(f"  - {c['company_name']} ({dom}) [{c['company_city']}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
