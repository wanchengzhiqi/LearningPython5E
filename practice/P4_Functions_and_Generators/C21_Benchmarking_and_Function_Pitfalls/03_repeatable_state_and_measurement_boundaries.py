"""Repeatable state, setup lifetime, warmup, and measurement boundaries.

The first two sections collect semantic traces, never performance conclusions.
Later timings use bounded synthetic data without printing inside the workload.
"""

import gc
import platform
import statistics
import sys
import timeit


NUMBER = 100
REPEAT = 4
WARMUP = 2


def section(title):
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def clean(rows):
    return [text.strip() for text in rows]


def setup_lifetime_evidence():
    rows = (" A ", " B ", " C ")
    state = {}
    setup_events, sizes = [], []

    def setup_once_per_batch():
        state["upstream"] = iter(rows)
        setup_events.append("setup")

    def consume_shared():
        # Deliberately instrumented broken workload; not a speed benchmark.
        sizes.append(len(clean(state["upstream"])))

    bad_timer = timeit.Timer(consume_shared, setup=setup_once_per_batch)
    bad_timer.repeat(number=3, repeat=2)  # Timings intentionally discarded.
    assert setup_events == ["setup", "setup"]
    assert sizes == [3, 0, 0, 3, 0, 0]
    print("setup events ->", setup_events, "; rows per execution ->", sizes)
    print("setup runs once per batch, not once per logical execution.")

    sizes.clear()

    def consume_fresh():
        sizes.append(len(clean(iter(rows))))

    timeit.Timer(consume_fresh).repeat(number=3, repeat=2)
    assert sizes == [3] * 6
    print("fresh source in each statement ->", sizes)
    print("These logged trials expose state lifetime; their timings are unused.")


def accumulator_evidence():
    shared = []

    def polluted():
        shared.extend(("a", "b"))
        return len(shared)

    observed = [polluted(), polluted(), polluted()]
    assert observed == [2, 4, 6]

    def isolated():
        local = []
        local.extend(("a", "b"))
        return len(local)

    assert [isolated(), isolated(), isolated()] == [2, 2, 2]
    print("shared accumulator lengths ->", observed)
    print("Fresh local accumulator -> [2, 2, 2]; warmup must not leak state.")


def clean_with_events(rows):
    result, events = [], []
    for index, text in enumerate(rows):
        value = text.strip()
        result.append(value)
        events.append(("cleaned", index, value))
    return result, events


def main():
    section("1. Setup is not a per-execution iterator reset")
    setup_lifetime_evidence()

    section("2. State pollution can survive a warmup")
    accumulator_evidence()

    section("3. Reproducible conditions and correctness before timing")
    rows = tuple([" Start ", " Quit ", " ", " Subtitle "] * 40)
    expected = ["Start", "Quit", "", "Subtitle"] * 40
    assert clean(rows) == expected
    logged, events = clean_with_events(rows)
    assert logged == expected and len(events) == len(rows)
    assert clean([]) == [] and clean_with_events([]) == ([], [])
    assert rows[0] == " Start "
    print("sys.version ->", sys.version)
    print("sys.executable ->", sys.executable)
    print("platform ->", platform.platform())
    print("input rows ->", len(rows))
    print("number ->", NUMBER, "; repeat ->", REPEAT, "; warmup ->", WARMUP)
    gc_before = gc.isenabled()
    print("GC before ->", gc_before, "; timeit uses temporary cyclic-GC disable")

    # All callables allocate fresh output state. Source tuple is read-only.
    # These variants have deliberately DIFFERENT extra-work contracts.
    variants = [
        ("clean_only", lambda: clean(rows),
         "fresh traversal + strip + output list; no input copy or event log"),
        ("copy_then_clean", lambda: clean(list(rows)),
         "also includes shallow input list copy and its disposal"),
        ("clean_and_record_events", lambda: clean_with_events(rows),
         "also allocates an event list and per-row tuples; not console/disk I/O"),
    ]

    section("4. Additional work changes the measurement question")
    for name, run, boundary in variants:
        for _ in range(WARMUP):
            run()
        samples = timeit.Timer(run).repeat(number=NUMBER, repeat=REPEAT)
        per_call_us = [sample / NUMBER * 1_000_000 for sample in samples]
        assert len(samples) == REPEAT
        print(name, "->", boundary)
        print("raw batch seconds ->", samples)
        print("microseconds / full call ->", per_call_us)
        print("min observed ->", min(per_call_us))
        print("median of batch averages ->", statistics.median(per_call_us))
    assert gc.isenabled() == gc_before
    assert rows[0] == " Start "
    print("Common included work: callable/loop overhead and temporary disposal.")
    print("Excluded: fixture, semantic traces, assertions, warmup, report/stdout.")
    print("Warmup reuses no consumable or accumulator from a timed invocation.")
    print("Source is reused read-only; only copy_then_clean adds an input copy.")
    print("Added logging/copy is part of that variant's contract, not free noise.")
    print("Fixed order and a few warmups do not establish statistical significance.")
    print("No speed order, speedup guarantee, or real-I/O claim is asserted.")
    print("OK: setup lifetime, per-call state, warmup, and extra-work boundaries")


if __name__ == "__main__":
    main()
