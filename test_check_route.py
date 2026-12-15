import unittest
from check_route import compare, largest_gap


class RouteTest(unittest.TestCase):
    route = [(0, 0, 179.999), (10, 0, -179.999)]

    def test_wrap_and_exclude(self):
        result = compare(self.route, [(5, 0, -180), (10, 0, -179.999), (11, 0, 0)], 0.01)
        self.assertEqual(result[:4], (2, 1, 0, None))

    def test_earliest_failure_and_distance(self):
        result = compare(self.route, [(10, 0, -180), (5, 0, 179.999)], 5)
        self.assertEqual(result[:4], (2, 0, 2, 5))
        self.assertAlmostEqual(result[4], 111.195, places=2)

    def test_no_overlap_or_duplicate_time(self):
        with self.assertRaises(ValueError):
            compare(self.route, [(12, 0, 0)], 5)
        with self.assertRaises(ValueError):
            compare(self.route * 2, [(0, 0, 0)], 5)

    def test_gaps_include_both_ends_and_ignore_out_of_range_samples(self):
        for times, gap in [([8, 9], 8), ([1, 2], 8), ([9, 1, 1, 12], 8), ([5], 5)]:
            self.assertEqual(largest_gap(self.route, [(t, 0, 0) for t in times]), gap)
