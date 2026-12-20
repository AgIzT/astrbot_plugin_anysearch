import json
import unittest

from batch import parse_batch_queries


class BatchQueriesTest(unittest.TestCase):
    def test_nulls_are_skipped_before_converting_to_text(self):
        values = [None, " A ", {"query": None}, "None", "null"]
        expected = [{"query": q} for q in ("A", "None", "null")]
        for queries in (values, tuple(values), json.dumps(values)):
            with self.subTest(queries=queries):
                self.assertEqual(parse_batch_queries(queries), expected)

    def test_no_valid_queries(self):
        for queries in ([None], '[null, {"query": null}]', "null", [None, {}, " "]):
            with self.subTest(queries=queries):
                self.assertEqual(parse_batch_queries(queries), [])

    def test_only_valid_items_count_towards_the_limit(self):
        queries = [None, "A", {"query": None}, " ", "B", "C", "D", "E", "F"]
        self.assertEqual(parse_batch_queries(queries), [{"query": q} for q in "ABCDE"])

    def test_options_are_preserved_without_mutating_input(self):
        item = {"query": " A ", "max_results": 8, "freshness": "week"}
        self.assertEqual(parse_batch_queries([None, item]), [{**item, "query": "A"}])
        self.assertEqual(item["query"], " A ")

    def test_comma_separated_text(self):
        self.assertEqual(parse_batch_queries(" A, ,B "), [{"query": "A"}, {"query": "B"}])
