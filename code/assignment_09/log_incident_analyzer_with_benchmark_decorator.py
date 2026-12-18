"""
Assignment 9: Log Incident Analyzer (Generators & Decorators)
Log Incident Analyzer with Benchmark Decorator

Problem Statement:
Scan log lines for ERROR or CRITICAL entries using a generator, print an
incident summary, and measure how long the summary takes using a decorator.
"""

import time
from functools import wraps


def benchmark(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        print(f"[{func.__name__}] completed in {(end - start) * 1000:.3f}ms")
        return result
    return wrapper


def stream_alerts(log_lines):
    for line_num, line in enumerate(log_lines, start=1):
        if "ERROR" in line or "CRITICAL" in line:
            yield (line_num, line.strip())


@benchmark
def generate_incident_summary(log_lines):
    alerts = list(stream_alerts(log_lines))

    print(f"Found {len(alerts)} critical incidents:")

    for line_no, msg in alerts:
        print(f"Line {line_no}: {msg}")

    return alerts


if __name__ == "__main__":
    simulate_logs = [
        "2026-11-27 10:00:01 INFO User login succeeded",
        "2026-11-27 10:01:14 WARNING High memory usage (82%)",
        "2026-11-27 10:02:45 ERROR Database connection timeout",
        "2026-11-27 10:05:00 CRITICAL Payment gateway unreachable",
    ]

    generate_incident_summary(simulate_logs)
