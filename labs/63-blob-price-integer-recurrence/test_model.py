import unittest
from model import integer_exponential, next_excess, unsafe_real_exponential, CalculationLimit, MAX_WORD, HISTORICAL_UPDATE_FRACTION

class BlobPriceTests(unittest.TestCase):
    def test_hand_calculated_term_vectors(self):
        for f, n, d, expected in ((1, 0, 1, 1), (1, 1, 1, 2), (1, 2, 1, 6), (2, 2, 1, 13), (1, 3, 1, 16), (1, 2, 2, 2), (7, 0, 9, 7), (0, 9, 1, 0)):
            self.assertEqual(integer_exponential(f, n, d), expected)

    def test_real_exponential_negative_control(self):
        # Integer terms 1,2,2,1 sum to6; floor(exp(2)) is7.
        self.assertEqual(integer_exponential(1, 2, 1), 6)
        self.assertEqual(unsafe_real_exponential(1, 2, 1), 7)

    def test_zero_and_historical_fixture(self):
        self.assertEqual(integer_exponential(1, 0, HISTORICAL_UPDATE_FRACTION), 1)
        self.assertEqual(integer_exponential(1, HISTORICAL_UPDATE_FRACTION, HISTORICAL_UPDATE_FRACTION), 2)

    def test_monotonic_small_domain(self):
        for f in range(5):
            for d in range(1, 9):
                values = [integer_exponential(f, n, d) for n in range(25)]
                self.assertEqual(values, sorted(values))
                self.assertGreaterEqual(values[0], f)

    def test_limit_never_returns_partial_price(self):
        with self.assertRaises(CalculationLimit):
            integer_exponential(1, 2, 1, max_terms=3)
        self.assertEqual(integer_exponential(1, 2, 1, max_terms=4), 6)
        with self.assertRaises(CalculationLimit):
            integer_exponential(1, MAX_WORD, 1)

    def test_invalid_inputs(self):
        for args in ((1, 1, 0), (-1, 0, 1), (1, -1, 1), (True, 1, 1), (1, MAX_WORD + 1, 1), (1, 1, 1, 0), (1, 1, 1, 1025)):
            with self.assertRaises(ValueError):
                integer_exponential(*args)

    def test_excess_floor_and_parent_carry(self):
        for p in range(10):
            for used in range(10):
                for target in range(1, 10):
                    expected = p + used - target
                    self.assertEqual(next_excess(p, used, target), expected if expected > 0 else 0)
        self.assertEqual(next_excess(3, 0, 2), 1)

    def test_excess_rejects_bad_fixture(self):
        for args in ((0, 0, 0), (-1, 0, 1), (MAX_WORD, MAX_WORD, 1)):
            with self.assertRaises(ValueError):
                next_excess(*args)

if __name__ == '__main__':
    unittest.main()
