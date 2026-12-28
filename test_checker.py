import unittest

import examples as store
from checker import check


class CheckerTests(unittest.TestCase):
    def assert_claim(self, claim, verdict, evidence):
        self.assertEqual(check(store.POLICY, claim), [(claim, verdict, evidence)])

    def test_supported_claims_keep_answer_order(self):
        self.assertEqual(check(store.POLICY, store.FULLY_SUPPORTED), [
            (store.REFUNDS, "supported", store.REFUNDS),
            (store.RETURNS, "supported", store.RETURNS),
        ])

    def test_invented_deadline(self):
        self.assert_claim(store.INVENTED, "not supported", store.RETURNS)

    def test_partly_supported_gift_voucher(self):
        self.assert_claim(store.HALF_RIGHT, "in between", store.RETURNS)

    def test_contradiction(self):
        self.assert_claim(store.CONTRADICTION, "not supported", store.DIGITAL)

    def test_off_topic_still_shows_policy_text(self):
        self.assert_claim(store.OFF_TOPIC, "not supported", store.RETURNS)

    def test_refund_deadline_cannot_justify_return_window(self):
        self.assert_claim(store.WRONG_DEADLINE, "not supported", store.RETURNS)

    def test_wording_outranks_a_matching_number(self):
        policy = "Refunds take 7 days. Returns take 30 days."
        claim = "Returns take 7 days."
        self.assertEqual(check(policy, claim), [
            (claim, "not supported", "Returns take 30 days."),
        ])

    def test_negation_added_to_answer(self):
        claim = "Orders over 500 rupees do not qualify for free shipping."
        self.assert_claim(claim, "not supported", store.SHIPPING)


if __name__ == "__main__":
    unittest.main()
