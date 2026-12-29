"""Compare measured motion tracks and event order offline. Input is JSON, not footage."""

import argparse
from bisect import bisect_left
from itertools import groupby
import json
import math
from pathlib import Path
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def mapping(value, label):
    require(isinstance(value, dict) and value, f"Expected a non-empty {label} object")
    for name in value:
        require(isinstance(name, str) and name.strip(), f"Missing {label} key")
    return value


def number(value, label, minimum=None):
    require(type(value) in (int, float) and abs(value) <= sys.float_info.max
            and (minimum is None or value >= minimum), f"Invalid number for {label}")
    return value


def trace(data, side, tracks, gap):
    row = mapping(data.get(side), side)
    trigger = row.get("trigger")
    require(isinstance(trigger, str) and trigger.strip(), f"{side} needs a trigger")
    samples = row.get("samples")
    require(isinstance(samples, list) and len(samples) >= 3, f"{side} needs at least 3 samples")
    times = []
    for i, sample in enumerate(samples):
        label = f"{side}.samples[{i}]"
        require(isinstance(sample, dict) and sample.keys() == tracks.keys() | {"ms"},
                f"{label} needs ms and exactly the declared tracks")
        for key, value in sample.items():
            number(value, f"{label}.{key}")
        t = sample["ms"]
        if times:
            require(0 < t - times[-1] <= gap, f"{label} has non-increasing time or exceeds max_gap_ms")
        else:
            require(t == 0, f"{side} must start at trigger time 0")
        times.append(t)
    events = mapping(row.get("events_ms"), f"{side}.events_ms")
    for key, value in events.items():
        require(number(value, f"{side}.{key}", 0) <= times[-1], f"Event {key} outside {side}")
    require(max(events.values()) > 0, f"{side} needs a post-trigger event")
    return trigger, events, times, samples


def at(times, samples, key, t):
    i = bisect_left(times, t)
    if times[i] == t:
        return samples[i][key]
    a, b = samples[i-1][key], samples[i][key]
    f = (t - times[i-1]) / (times[i] - times[i-1])
    return a + (b - a) * f


def excursion(samples, key):
    """Distance beyond the start/end envelope in each direction."""
    values = [s[key] for s in samples]
    lo, hi = sorted((values[0], values[-1]))
    return [lo - min(values), max(values) - hi]


def interval_errors(ticks, deltas):
    """Integrate absolute position error and compare signed slopes on the common grid."""
    weighted = []
    peak_speed = -1
    for i in range(1, len(ticks)):
        start, end = ticks[i - 1], ticks[i]
        dt = end - start
        left, right = deltas[i - 1], deltas[i]
        # When trajectories cross, |delta| is two triangles, not a trapezoid.
        # Scale by the larger endpoint to avoid squaring large measurements.
        if left < 0 < right or right < 0 < left:
            lo, hi = sorted((abs(left), abs(right)))
            ratio = lo / hi
            mean = (hi / 2) * (1 + ratio * ratio) / (1 + ratio)
        else:
            mean = abs(left) / 2 + abs(right) / 2
        weighted.append(mean * (dt / ticks[-1]))
        speed = abs((right - left) / dt) * 1000
        if speed > peak_speed:
            peak_speed, interval = speed, [start, end]
    return {"mean_abs_error": math.fsum(weighted), "max_velocity_error": peak_speed,
            "velocity_interval_ms": interval}


def compare(record):
    mapping(record, "measurement")
    tracks = mapping(record.get("tracks"), "tracks")
    require("ms" not in tracks, "ms is reserved for timestamps")
    gap = number(record.get("max_gap_ms"), "max_gap_ms", 0)
    tolerance = number(record.get("timing_tolerance_ms"), "timing_tolerance_ms", 0)
    trigger, ref_events, ref_times, ref = trace(record, "reference", tracks, gap)
    current, events, times, actual = trace(record, "actual", tracks, gap)
    require(trigger == current, "Use the same trigger and input sequence")
    require(times[-1] == ref_times[-1], "Compare the same observation window without retiming")
    require(ref_events.keys() == events.keys(), "Missing or unexpected events")

    issues = []
    offsets = {event: events[event] - ref_events[event] for event in events}
    for event, delta in offsets.items():
        if abs(delta) > tolerance:
            issues.append(f"event timing: {event}")
    previous = -1
    for _, group in groupby(sorted(ref_events, key=ref_events.get), key=ref_events.get):
        names = list(group)
        start, end = min(events[k] for k in names), max(events[k] for k in names)
        if start <= previous:
            issues.append("event order: " + ", ".join(names))
        if end - start > tolerance:
            issues.append("event synchrony: " + ", ".join(names))
        previous = end

    # Absolute elapsed time keeps real delays. Sampling the union catches peaks on either side.
    ticks = sorted(set(ref_times) | set(times))
    result = {}
    for key, spec in tracks.items():
        unit = mapping(spec, key).get("unit")
        require(isinstance(unit, str) and unit.strip(), f"Missing unit for {key}")
        limit = number(spec.get("tolerance"), key + ".tolerance", 0)
        deltas = []
        for t in ticks:
            delta = at(ref_times, ref, key, t) - at(times, actual, key, t)
            deltas.append(number(delta, key + ".error"))
        errors = [abs(d) for d in deltas]
        metrics = interval_errors(ticks, deltas)
        speed = number(metrics["max_velocity_error"], key + ".max_velocity_error")
        if "velocity_tolerance" in spec:
            budget = number(spec["velocity_tolerance"], key + ".velocity_tolerance", 0)
            metrics["velocity_tolerance"] = budget
            if speed > budget and not math.isclose(speed, budget, rel_tol=1e-12):
                issues.append(f"velocity: {key}")
        peak = max(errors)
        a, b = excursion(ref, key), excursion(actual, key)
        for label, delta in (("trajectory", peak), ("undershoot", abs(a[0] - b[0])),
                             ("overshoot", abs(a[1] - b[1]))):
            if number(delta, key) > limit and not math.isclose(delta, limit, rel_tol=1e-12):
                issues.append(f"{label}: {key}")
        result[key] = {
            "unit": unit, "tolerance": limit, "max_error": peak, "at_ms": ticks[errors.index(peak)],
            "start_error": errors[0], "end_error": errors[-1],
            "reference_excursion": a, "actual_excursion": b,
            **metrics,
        }
    return {"status": "mismatch" if issues else "matched", "matches": not issues,
            "trigger": trigger, "window_ms": times[-1], "timing_tolerance_ms": tolerance,
            "event_delta_ms": offsets, "tracks": result, "issues": issues,
            "scope": "Measured samples and events only. Replay and inspect the actual interaction."}


def unique(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), "Duplicate JSON key")
    return data


def parse(raw):
    def invalid(token):
        raise ValueError(f"Invalid JSON number: {token}")

    try:
        return compare(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique, parse_constant=invalid))
    except (RecursionError, OverflowError) as exc:
        raise ValueError("Invalid depth or numeric range") from exc


def compare_file(path):
    return parse(Path(path).read_bytes())


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("path", nargs="?", default="-", help="UTF-8 JSON file or - for stdin")
    args = cli.parse_args()
    try:
        result = parse(sys.stdin.buffer.read()) if args.path == "-" else compare_file(args.path)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    print(json.dumps(result, allow_nan=False))
    return int(not result["matches"])


if __name__ == "__main__":
    sys.exit(main())
