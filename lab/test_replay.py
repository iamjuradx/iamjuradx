import unittest

from replay import Event, SAMPLE, receive


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.seen = {}

    def test_full_trace(self):
        self.assertEqual([receive(self.seen, e) for e in SAMPLE],
                         ["MATCH", "REVIEW", "DUPLICATE", "MISSING", "CONFLICT"])

    def test_retries_store_one_record(self):
        for _ in range(100):
            receive(self.seen, SAMPLE[1])
        self.assertEqual(len(self.seen), 1)

    def test_conflict_keeps_first_payload(self):
        receive(self.seen, SAMPLE[0])
        self.assertEqual(receive(self.seen, SAMPLE[-1]), "CONFLICT")
        self.assertEqual(receive(self.seen, SAMPLE[0]), "DUPLICATE")

    def test_distinct_ids_are_independent(self):
        for key in ("A", "B"):
            self.assertEqual(receive(self.seen, Event(key, 5, 5)), "MATCH")

    def test_missing_never_matches(self):
        for i, pair in enumerate([(None, None), (5, None), (None, 5)]):
            self.assertEqual(receive(self.seen, Event(str(i), *pair)), "MISSING")

    def test_invalid_amounts_leave_no_rows(self):
        for value in (True, "5", 5.1, -1, 0, 2**63):
            with self.assertRaises(ValueError):
                receive(self.seen, Event("A", value, 5))
        self.assertEqual(receive(self.seen, Event("A", 5, 5)), "MATCH")

    def test_empty_identifier(self):
        with self.assertRaises(ValueError):
            receive(self.seen, Event(" ", 5, 5))

    def test_one_peso_difference(self):
        self.assertEqual(receive(self.seen, Event("A", 100, 101)), "REVIEW")


if __name__ == "__main__":
    unittest.main()
