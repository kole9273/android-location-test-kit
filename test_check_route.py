import unittest
from check_route import compare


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
