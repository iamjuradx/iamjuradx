import unittest

from replay import Event, SAMPLE, database, receive


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.db = database()
        self.addCleanup(self.db.close)

    def test_full_trace(self):
        self.assertEqual([receive(self.db, e) for e in SAMPLE],
                         ["MATCH", "REVIEW", "DUPLICATE", "MISSING", "CONFLICT"])

    def test_retries_store_one_record(self):
        for _ in range(100):
            receive(self.db, SAMPLE[1])
        self.assertEqual(self.db.execute("SELECT count(*) FROM events").fetchone(), (1,))

    def test_conflict_keeps_first_payload(self):
        receive(self.db, SAMPLE[0])
        self.assertEqual(receive(self.db, SAMPLE[-1]), "CONFLICT")
        self.assertEqual(receive(self.db, SAMPLE[0]), "DUPLICATE")

    def test_distinct_ids_are_independent(self):
        for key in ("A", "B"):
            self.assertEqual(receive(self.db, Event(key, 5, 5)), "MATCH")

    def test_missing_never_matches(self):
        for i, pair in enumerate([(None, None), (5, None), (None, 5)]):
            self.assertEqual(receive(self.db, Event(str(i), *pair)), "MISSING")

    def test_invalid_amounts_leave_no_rows(self):
        for value in (True, "5", 5.1, -1, 0, 2**63):
            with self.assertRaises(ValueError):
                receive(self.db, Event("A", value, 5))
        self.assertEqual(receive(self.db, Event("A", 5, 5)), "MATCH")

    def test_empty_identifier(self):
        with self.assertRaises(ValueError):
            receive(self.db, Event(" ", 5, 5))

    def test_one_peso_difference(self):
        self.assertEqual(receive(self.db, Event("A", 100, 101)), "REVIEW")


if __name__ == "__main__":
    unittest.main()
