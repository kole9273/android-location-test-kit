import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from check_route import compare, largest_gap, samples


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


class ProviderTest(unittest.TestCase):
    root = Path(__file__).resolve().parent
    expected = root / "fixtures/antimeridian-expected.csv"
    observed = root / "fixtures/antimeridian-observed.csv"

    def run_check(self, path, *args):
        return subprocess.run(
            [sys.executable, str(self.root / "check_route.py"), str(self.expected),
             str(path), "--max-gap", "2", *args],
            capture_output=True, text=True, timeout=15,
        )

    def test_recorded_gps_only(self):
        result = self.run_check(self.observed, "--provider", " GPS ")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("49 samples compared, 5 outside", result.stdout)

    def test_other_providers_can_mask_a_gap(self):
        with tempfile.TemporaryDirectory() as tmp:
            trace = Path(tmp) / "gap.csv"
            with self.observed.open(encoding="utf-8-sig", newline="") as src, trace.open("w", encoding="utf-8", newline="") as out:
                rows = csv.DictReader(src)
                writer = csv.DictWriter(out, fieldnames=rows.fieldnames)
                writer.writeheader()
                for row in rows:
                    if row["provider"].strip().casefold() == "gps" and 10 <= float(row["elapsed_seconds"]) < 13:
                        continue
                    writer.writerow(row)
            self.assertEqual(self.run_check(trace).returncode, 0)
            result = self.run_check(trace, "--provider", "gps")
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn("4.063796 s", result.stdout)

    def test_provider_required_only_for_filtering(self):
        self.assertTrue(list(samples(self.expected)))
        for file, label, message in [
            (self.expected, "gps", "provider column"),
            (self.observed, "satellite", "no observations for provider"),
            (self.observed, " ", "nonempty provider"),
        ]:
            result = self.run_check(file, "--provider", label)
            self.assertEqual(result.returncode, 2)
            self.assertIn(message, result.stderr)

    def test_provider_column_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "mixed.csv"
            header = "elapsed_s,latitude,longitude,provider"
            for columns, row in [(header, "1,2,3,"), (header + ",provider", "1,2,3,gps,network")]:
                path.write_text(columns + "\n" + row, encoding="utf-8-sig")
                with self.assertRaises(ValueError):
                    list(samples(path, "gps"))
            path.write_text(header + "\n1,2,3, GpS ", encoding="utf-8-sig")
            self.assertEqual(list(samples(path, "gps")), [(1, 2, 3)])
            with self.assertRaises(ValueError):
                list(samples(path, ""))
