"""Generate and audit deterministic fictional motor claim records."""
import csv
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
import random

AS_OF = date(2026, 12, 1)
CATEGORY = {"impact": "collision", "scratch": "cosmetic", "broken glass": "glass"}

def fixture():
    rng = random.Random(42)
    rows = []
    for i in range(1, 501):
        incident = AS_OF - timedelta(days=rng.randint(10, 365))
        event = rng.choice(list(CATEGORY))
        rows.append(dict(claim_id=f"C{i:04}", incident_date=str(incident),
                         reported_date=str(incident + timedelta(days=rng.randint(0, 9))),
                         event=event, category=CATEGORY[event]))
    rows[0]["category"] = " COLLISION " if rows[0]["category"] == "collision" else " " + rows[0]["category"].upper() + " "
    rows[1]["reported_date"] = ""
    rows[2]["incident_date"] = "2026-02-30"
    rows[3]["reported_date"] = "2020-01-01"
    rows[4]["category"] = "collision" if rows[4]["event"] != "impact" else "glass"
    rows[5]["event"] = "unmapped scenario"
    rows[6]["reported_date"] = "2026-12-02"
    rows[8]["category"] = ""
    rows.append(rows[7].copy())
    return rows

def audit(rows):
    ids = Counter(r["claim_id"].strip() for r in rows if r["claim_id"].strip())
    issues, normalized = [], []
    for index, row in enumerate(rows, 1):
        row_out = row.copy()
        def issue(rule, field, action="review"):
            issues.append(dict(row_number=index, claim_id=row["claim_id"],
                               rule=rule, field=field, action=action))
        for field in row:
            if not row[field].strip():
                issue("required_value_missing", field)
        if ids[row["claim_id"].strip()] > 1:
            issue("duplicate_claim_id", "claim_id")
        parsed = {}
        for field in ("incident_date", "reported_date"):
            if row[field].strip():
                try:
                    value = date.fromisoformat(row[field])
                    if value.isoformat() != row[field]:
                        raise ValueError("noncanonical date")
                    parsed[field] = value
                    if value > AS_OF:
                        issue("date_after_audit_cutoff", field)
                except ValueError:
                    issue("invalid_iso_date", field)
        if len(parsed) == 2 and parsed["reported_date"] < parsed["incident_date"]:
            issue("report_before_incident", "reported_date")
        category = row["category"].strip().lower()
        expected = CATEGORY.get(row["event"])
        if row["event"].strip() and expected is None:
            issue("event_not_mapped", "event")
        if category and category not in CATEGORY.values():
            issue("unknown_category", "category")
        elif category and expected and category != expected:
            issue("category_event_mismatch", "category")
        elif category in CATEGORY.values() and category != row["category"]:
            row_out["category"] = category
            issue("category_format_normalized", "category", "normalized")
        normalized.append(row_out)
    return issues, normalized

def write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def main():
    out = Path("outputs")
    out.mkdir(exist_ok=True)
    rows = fixture()
    issues, normalized = audit(rows)
    counts = Counter((i["rule"], i["action"]) for i in issues)
    write(out / "synthetic_claims.csv", rows)
    write(out / "normalized_claims.csv", normalized)
    write(out / "review_log.csv", issues)
    write(out / "rule_summary.csv", [dict(rule=r, action=a, findings=n)
                                   for (r, a), n in sorted(counts.items())])
    flagged = len({i["row_number"] for i in issues if i["action"] == "review"})
    print(f"{len(rows)} rows; {flagged} for review; {len(issues)} findings; "
          f"{sum(i['action'] == 'normalized' for i in issues)} safe formatting fix.")

if __name__ == "__main__":
    main()
