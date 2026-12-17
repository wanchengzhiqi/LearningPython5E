"""Bounded perf_counter/timeit measurements with explicit units and scope.

Only synthetic memory data and stdout. No speed ordering is asserted.
Official interface: https://docs.python.org/3.14/library/timeit.html
"""

import gc
import platform
import statistics
import sys
import time
import timeit


NUMBER = 200
REPEAT = 5
WARMUP = 3


def section(title):
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def clean_texts(rows):
    return [text.strip() for text in rows]


def show_samples(label, samples):
    # Each sample is a TOTAL for NUMBER complete dataset transformations.
    per_call_us = [seconds / NUMBER * 1_000_000 for seconds in samples]
    print(label)
    print("raw batch seconds ->", samples)
    print("microseconds / complete call ->", per_call_us)
    print("min observed us/call ->", min(per_call_us))
    print("median of batch averages, us/call ->", statistics.median(per_call_us))
    print("The median is not a median of individual call latencies.")


def main():
    section("1. Environment and correctness, outside all timing intervals")
    rows = tuple([" Start ", " Quit ", " ", " Subtitle "] * 50)
    expected = ["Start", "Quit", "", "Subtitle"] * 50
    assert clean_texts(rows) == expected
    assert clean_texts(()) == []
    assert len(rows) == 200 and rows[0] == " Start "
    print("sys.version ->", sys.version)
    print("sys.executable ->", sys.executable)
    print("platform ->", platform.platform())
    clock = time.get_clock_info("perf_counter")
    print("clock ->", clock.implementation, "; resolution seconds ->", clock.resolution)
    print("input rows ->", len(rows))
    print("number ->", NUMBER, "; repeat ->", REPEAT, "; warmup calls ->", WARMUP)
    gc_before = gc.isenabled()
    print("GC before ->", gc_before)

    def logical_run():
        # New list and a fresh tuple traversal every call; discard the result.
        # The wrapper call and disposal are part of the measured workload.
        clean_texts(rows)

    for _ in range(WARMUP):
        logical_run()

    section("2. perf_counter: subtract timestamps around a bounded batch")
    manual_samples = []
    for _ in range(REPEAT):
        start = time.perf_counter()
        for _ in range(NUMBER):
            logical_run()
        elapsed = time.perf_counter() - start
        manual_samples.append(elapsed)
    show_samples("manual loop", manual_samples)
    print("Manual timing keeps the incoming GC policy; loop overhead is included.")

    section("3. timeit: number is executions per batch; repeat is batch count")
    timer = timeit.Timer(logical_run)
    one_batch = timer.timeit(number=NUMBER)
    samples = timer.repeat(repeat=REPEAT, number=NUMBER)
    assert len(samples) == REPEAT
    assert gc.isenabled() == gc_before
    print("separate timeit(number) batch seconds ->", one_batch)
    print("separate batch us/call ->", one_batch / NUMBER * 1_000_000)
    show_samples("timeit.repeat", samples)
    print("repeat contains number * repeat =", NUMBER * REPEAT, "logical calls.")
    print("This script also runs warmups and one separate number-call batch.")
    print("timeit temporarily disables cyclic GC by default, then restores it.")

    section("4. Read units and evidence without inventing a universal winner")
    print("Divide each batch by number, not by number * repeat.")
    print("One logical call processes the WHOLE dataset, not one record.")
    print("min: lowest observed batch average under these conditions.")
    print("median: descriptive batch summary; neither is a speed guarantee.")
    print("Include: callable/loop overhead, traversal, strip, list creation/disposal.")
    print("Exclude: imports, source fixture, assertions, warmups, reporting/stdout.")
    print("No input copy: tuple and strings are reused read-only; output is new.")
    print("Manual and timeit harness/GC conditions differ; do not rank the timers.")
    print("Warmup does not prove steady state; no cold-start or production claim.")
    print("OK: timer interfaces, bounded counts, units, and evidence limits")


if __name__ == "__main__":
    main()
