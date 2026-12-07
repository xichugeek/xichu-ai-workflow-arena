import unittest

from ledger import summarize


class VisibleTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(summarize([]), {})

    def test_sales_in_one_store(self):
        rows = [
            {"store": "A", "id": "s1", "kind": "sale", "cents": 350},
            {"store": "A", "id": "s2", "kind": "sale", "cents": 50},
        ]
        self.assertEqual(summarize(rows), {"A": 400})

    def test_multiple_stores(self):
        rows = [
            {"store": "A", "id": "s1", "kind": "sale", "cents": 350},
            {"store": "B", "id": "s2", "kind": "sale", "cents": 120},
        ]
        self.assertEqual(summarize(rows), {"A": 350, "B": 120})

    def test_unmatched_void(self):
        rows = [
            {"store": "A", "id": "v1", "kind": "void", "original_id": "s1"},
            {"store": "A", "id": "s2", "kind": "sale", "cents": 120},
        ]
        self.assertEqual(summarize(rows), {"A": 120})

    def test_simple_void(self):
        rows = [
            {"store": "A", "id": "s1", "kind": "sale", "cents": 350},
            {"store": "A", "id": "v1", "kind": "void", "original_id": "s1"},
            {"store": "A", "id": "s2", "kind": "sale", "cents": 120},
        ]
        self.assertEqual(summarize(rows), {"A": 120})
