"""Compare CSV samples on the short synthetic routes in this kit."""
import argparse
import csv
import math
from bisect import bisect_right
from pathlib import Path


def samples(path, provider=None):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if provider is not None:
            provider = provider.strip().casefold()
            if not provider:
                raise ValueError("Specify a nonempty provider")
            if (reader.fieldnames or []).count("provider") != 1:
                raise ValueError(f"{path}: --provider needs one provider column")
        matched = False
        for row in reader:
            if provider is not None:
                name = (row.get("provider") or "").strip().casefold()
                if not name:
                    raise ValueError(f"{path} line {reader.line_num}: missing provider")
                if name != provider:
                    continue
            matched = True
            try:
                t = float(row.get("elapsed_seconds", row.get("elapsed_s")))
                lat, lon = float(row["latitude"]), float(row["longitude"])
                if not (math.isfinite(t) and t >= 0 and -90 <= lat <= 90 and -180 <= lon <= 180):
                    raise ValueError
            except (TypeError, KeyError, ValueError):
                raise ValueError(f"{path} line {reader.line_num}: invalid time or coordinates") from None
            yield t, lat, lon
        if provider is not None and not matched:
            raise ValueError(f"{path}: no observations for provider {provider!r}")


def compare(expected, observed, tolerance):
    times = [p[0] for p in expected]
    if len(times) < 2 or any(a >= b for a, b in zip(times, times[1:])):
        raise ValueError("Expected route needs two or more increasing timestamps")
    count = failures = excluded = 0
    worst = 0
    first = None
    for t, lat, lon in observed:
        if not times[0] <= t <= times[-1]:
            excluded += 1
            continue
        i = min(bisect_right(times, t), len(times) - 1)
        start, y, x = expected[i - 1]
        end, y2, x2 = expected[i]
        fraction = (t - start) / (end - start)
        y += fraction * (y2 - y)
        x += fraction * ((x2 - x + 180) % 360 - 180)
        dy, dx = math.radians(lat - y), math.radians(lon - x)
        h = math.sin(dy / 2)**2 + math.cos(math.radians(lat)) * math.cos(math.radians(y)) * math.sin(dx / 2)**2
        error = 12742000 * math.asin(math.sqrt(min(1, h)))
        worst = max(worst, error)
        count += 1
        if error > tolerance:
            failures += 1
            first = t if first is None else min(first, t)
    if not count:
        raise ValueError("No observations within the expected time range")
    return count, excluded, failures, first, worst


def largest_gap(expected, observed):
    """Include the intervals from launch and to the expected end of playback."""
    start, end = expected[0][0], expected[-1][0]
    timestamps = [start, *sorted(t for t, _, _ in observed if start <= t <= end), end]
    return max(b - a for a, b in zip(timestamps, timestamps[1:]))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("expected", type=Path)
    cli.add_argument("observed", type=Path)
    cli.add_argument("--meters", type=float, default=5)
    cli.add_argument("--max-gap", type=float, help="Maximum interval in seconds, including both route ends")
    cli.add_argument("--provider", help="Only compare matching observed provider values, ignoring case")
    args = cli.parse_args()
    if args.max_gap is not None and not (0 < args.max_gap < math.inf):
        cli.error("Use a positive, finite maximum gap")
    if not math.isfinite(args.meters) or args.meters < 0:
        cli.error("Use a finite nonnegative tolerance")
    try:
        expected = list(samples(args.expected))
        observed = list(samples(args.observed, args.provider))
        n, skipped, bad, first, peak = compare(expected, observed, args.meters)
        gap = largest_gap(expected, observed)
    except (ValueError, OSError, csv.Error) as exc:
        cli.error(str(exc))
    print(f"{n} samples compared, {skipped} outside route time, {bad} over {args.meters:g} m, maximum {peak:.3f} m")
    print(f"Longest interval including route ends: {gap:.6f} s")
    sparse = args.max_gap is not None and gap > args.max_gap
    if sparse:
        print(f"Interval exceeds {args.max_gap:g} s")
    if bad:
        print(f"First mismatch at {first:g} s")
    if bad or sparse:
        raise SystemExit(1)
