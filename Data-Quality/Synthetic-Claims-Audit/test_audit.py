from collections import Counter
import unittest
from audit import audit, fixture

class AuditTests(unittest.TestCase):
    def test_seeded_case(self):
        rows = fixture()
        issues, corrected = audit(rows)
        self.assertEqual(len(rows), 501)
        self.assertEqual(Counter(i["rule"] for i in issues), {
            "category_format_normalized": 1, "required_value_missing": 2,
            "invalid_iso_date": 1, "report_before_incident": 1,
            "category_event_mismatch": 1, "event_not_mapped": 1,
            "date_after_audit_cutoff": 1, "duplicate_claim_id": 2})
        self.assertEqual([i for i in range(len(rows)) if rows[i] != corrected[i]], [0])
        self.assertEqual(len({i["row_number"] for i in issues if i["action"] == "review"}), 9)
        self.assertEqual(rows[7], rows[-1])

    def test_clean_data_and_idempotence(self):
        issues, corrected = audit(fixture())
        after, twice = audit(corrected)
        self.assertEqual(twice, corrected)
        self.assertEqual(after, [i for i in issues if i["action"] == "review"])
        self.assertEqual(audit([corrected[0]])[0], [])

if __name__ == "__main__":
    unittest.main()
