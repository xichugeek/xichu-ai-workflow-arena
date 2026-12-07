import copy
import unittest

from ledger import summarize


class HiddenTests(unittest.TestCase):
    def test_void_precedes_sale_and_iterator_is_consumed_once(self):
        rows = [
            {"store": "A", "id": "v1", "kind": "void", "original_id": "s1"},
            {"store": "A", "id": "s1", "kind": "sale", "cents": 350},
        ]
        before = copy.deepcopy(rows)
        self.assertEqual(summarize(iter(rows)), {})
        self.assertEqual(rows, before)

    def test_overlapping_id_and_retry_are_store_scoped(self):
        sale_a = {"store": "A", "id": "s1", "kind": "sale", "cents": 350}
        sale_b = {"store": "B", "id": "s1", "kind": "sale", "cents": 120}
        void_b = {"store": "B", "id": "v1", "kind": "void", "original_id": "s1"}
        rows = [sale_b, void_b, sale_a, dict(sale_a), dict(void_b)]
        self.assertEqual(summarize(rows), {"A": 350})
