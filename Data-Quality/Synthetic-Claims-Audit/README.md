# Synthetic Insurance Claims Data Quality Audit

This portfolio exercise checks a fictional motor claims register before it is used for reporting. It uses no employer data, schema, rules, files, or systems. The aim is to route questionable records to reviewers while automatically correcting only reversible formatting errors.

## Dataset and scope

The standard-library Python generator creates 500 fictional claims with seed 42, then injects known defects and appends a duplicate record. Rows contain only a claim ID, incident date, report date, event, and category. The simulated audit cutoff is December 1, 2026. A claim ID is expected to identify one row in this simplified register; a real multi-record claims system might use a different key.

## Audit rules and actions

| Check | Action |
| --- | --- |
| Required value missing | Review with the record owner; do not infer missing data. |
| Claim ID repeated | Review every row in the duplicate group; do not delete any row. |
| Date malformed, after the audit cutoff, or report dated before incident | Review against source evidence; do not guess a date. |
| Event not mapped, category unknown, or category conflicts with the fictional event mapping | Queue for classification review; do not overwrite the classification. |
| Category differs only in case or surrounding spaces, with no known classification conflict | Normalize on a copy and record the action. |

The audit logs all findings separately with row number, claim ID, field, rule, and action. Count distinct row numbers for the review queue; finding counts can include several checks for one row. The original data remains unchanged, and the normalized CSV still contains unresolved records.

## Reproduced results

The seeded run produced **501 rows**, **9 rows requiring review (1.80%)**, and **1 formatting correction**. The review queue contains nine findings: two missing values, two duplicate-group rows, and one each for invalid date, report before incident, future date, conflicting category and unmapped event. Unknown category is checked but not injected in this fixture.

A reviewer could start with duplicate IDs before calculating claim counts, then resolve date and classification issues before publishing timing or loss-category reports. These figures reflect chosen synthetic defects, not an actual insurer’s error rates, savings, or operating results.

## Reproduce

From this directory, using Python 3.10+ and no external dependencies:

```bash
python audit.py
python -m unittest -v
```

The generated `outputs/` directory contains the original fixture, a normalized copy, a row-level review log, and rule-level counts. The tests verify the seeded finding counts, that no substantive data is overwritten, and that running normalization again makes no additional changes.

## Limits

This is a deterministic audit demo, not a classifier or a production quality assessment. It does not resolve duplicate identity, verify source documents, infer missing facts, or quantify operational impact.
