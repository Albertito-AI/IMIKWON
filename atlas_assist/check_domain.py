import unittest
from domain import EXAMPLE, analyse


class BudgetTests(unittest.TestCase):
    def test_review_reuses_no_discount(self):
        draft, review = analyse(EXAMPLE)["plans"]
        self.assertTrue(draft["within_estimated_budget"])
        self.assertFalse(review["within_estimated_budget"])
        self.assertEqual(review["largest_common_output_cap"], 5542)
        self.assertEqual(review["shortfall_usd"], "0.052992")

    def test_exact_minimum_cap(self):
        data = {**EXAMPLE, "input_ceiling": 1, "output_price": 1, "max_output": 512,
                "request_bytes": [392], "budget_usd": 0.005}
        plan = analyse(data)["plans"][0]
        self.assertTrue(plan["within_estimated_budget"])
        self.assertEqual(plan["largest_common_output_cap"], 512)
        data["budget_usd"] = 0.004999
        self.assertIsNone(analyse(data)["plans"][0]["largest_common_output_cap"])

    def test_never_suggest_above_cli_cap(self):
        self.assertEqual(analyse({**EXAMPLE, "budget_usd": 100})["plans"][-1]
                         ["largest_common_output_cap"], 32768)
