import json
import unittest
from pathlib import Path
from unittest.mock import patch
import check


class Tests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path(__file__).with_name("fixture.json").read_text())

    def test_false_match(self):
        rows = check.evaluate(self.data)
        self.assertEqual(rows[0][-2:], ("MATCH", False))
        self.assertEqual(sum(r[-1] for r in rows), 4)

    def test_reference(self):
        items = [{"id": key, "total_cop": correct} for key, _, correct, _ in reversed(check.CASES)]
        rows = check.evaluate({"items": items})
        self.assertTrue(all(r[-1] for r in rows))
        self.assertEqual(rows[2][-2], "MISSING")

    def test_ids(self):
        for key in ("F02", "XYZ", None):
            self.data["items"][0]["id"] = key
            with self.assertRaises(ValueError):
                check.evaluate(self.data)

    def test_missing(self):
        self.data["items"].pop()
        with self.assertRaises(ValueError):
            check.evaluate(self.data)

    def test_bad_values(self):
        for value in (False, 0, -1, 1.5, "99"):
            self.data["items"][0]["total_cop"] = value
            with self.assertRaises(ValueError):
                check.evaluate(self.data)

    @patch("check.urllib.request.urlopen")
    def test_mock_api(self, call):
        response = {"status": "completed", "output": [{"type": "message", "content": [
            {"type": "output_text", "text": json.dumps(self.data)}]}]}
        call.return_value.__enter__.return_value.read.return_value = json.dumps(response)
        self.assertEqual(check.extract("fake"), self.data)
        body = json.loads(call.call_args.args[0].data)
        self.assertNotIn("83190000", body["input"])
        self.assertFalse(body["store"])
        self.assertTrue(body["text"]["format"]["strict"])

    @patch("check.urllib.request.urlopen")
    def test_refusal(self, call):
        response = {"status": "completed", "output": [
            {"type": "message", "content": [{"type": "refusal"}]}]}
        call.return_value.__enter__.return_value.read.return_value = json.dumps(response)
        with self.assertRaises(ValueError):
            check.extract("fake")
