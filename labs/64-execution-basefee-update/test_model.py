from fractions import Fraction
import unittest
from model import next_base_fee, unsafe_symmetric_signed_delta

class ExecutionPriceTests(unittest.TestCase):
    def test_target_is_unchanged(self):
        self.assertEqual(next_base_fee(1000, 10, 20), 1000)

    def test_small_fee_up_and_down_are_asymmetric(self):
        self.assertEqual(next_base_fee(1, 11, 20), 2)
        self.assertEqual(next_base_fee(1, 9, 20), 1)
        self.assertEqual(next_base_fee(1, 0, 20), 1)

    def test_negative_control_fails_on_both_sides(self):
        self.assertEqual(unsafe_symmetric_signed_delta(1, 11, 20), 1)
        self.assertEqual(unsafe_symmetric_signed_delta(1, 9, 20), 0)

    def test_full_and_empty_vectors(self):
        self.assertEqual(next_base_fee(1000, 20, 20), 1125)
        self.assertEqual(next_base_fee(1000, 0, 20), 875)

    def test_multiply_before_dividing(self):
        self.assertEqual(next_base_fee(1000, 11, 20), 1012)
        self.assertEqual(next_base_fee(1000, 9, 20), 988)

    def test_odd_limit_uses_floor_target(self):
        self.assertEqual(next_base_fee(1000, 2, 5), 1000)
        self.assertEqual(next_base_fee(1000, 5, 5), 1187)

    def test_small_domain_against_exact_rational_oracle(self):
        count = 0
        for fee in (1, 2, 7, 8, 9, 15, 16, 17, 100, 1000):
            for limit in range(2, 22):
                target = limit // 2
                for used in range(limit + 1):
                    distance = abs(used - target)
                    magnitude = int(Fraction(fee * distance, target * 8))
                    expected = fee if used == target else fee + max(magnitude, 1) if used > target else fee - magnitude
                    self.assertEqual(next_base_fee(fee, used, limit), expected)
                    count += 1
        self.assertEqual(count, 2500)

    def test_invalid_fixtures(self):
        for args in ((0, 0, 2), (1, 0, 1), (1, 3, 2), (-1, 0, 2), (1, -1, 2), (True, 0, 2), (1, 0.0, 2)):
            with self.assertRaises(ValueError):
                next_base_fee(*args)

if __name__ == '__main__':
    unittest.main()
