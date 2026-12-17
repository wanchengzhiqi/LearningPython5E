"""Shared iterator vs the timeit measurement contract.

Run:  py -3.14 iterator_contract_lab.py
"""

import statistics
import sys
import timeit

N = 3000
ROWS = tuple((f"ui.{i}", f" Label {i} ", i % 4 != 0) for i in range(N))


def transform(rows):
    return [
        (key, text.strip().lower())
        for key, text, enabled in rows
        if enabled
    ]


EXPECTED = transform(ROWS)
assert len(EXPECTED) == 2250
assert EXPECTED[0] == ("ui.1", "label 1")
assert EXPECTED[-1] == ("ui.2999", "label 2999")

print("python:", sys.version.split()[0], "|", sys.executable)
print()

# ------------------------------------------------------------------ Q1
print("== the same call on a reusable iterable vs on an iterator ==")
print("transform(ROWS) twice     :", len(transform(ROWS)), len(transform(ROWS)))
_it = iter(ROWS)
print("transform(iter(ROWS)) twice:", len(transform(_it)), len(transform(_it)))
print("iter(it) is it            :", iter(_it) is _it)
print()

shared = iter(ROWS)


def bad_task():
    return transform(shared)


bad_counts = [len(bad_task()) for _ in range(3)]
print("bad_counts:", bad_counts)

totals = timeit.repeat(bad_task, number=100, repeat=5)
print("after exhaustion, totals (s)     :", [f"{t:.9f}" for t in totals])
print("after exhaustion, per call (ns)  :", [f"{t / 100 * 1e9:.1f}" for t in totals])

# same bug, but the iterator is still fresh when timing starts
shared2 = iter(ROWS)


def bad_task_2():
    return transform(shared2)


totals2 = timeit.repeat(bad_task_2, number=100, repeat=5)
print("fresh iterator, totals (ms)      :", [f"{t * 1e3:.4f}" for t in totals2])
print("fresh iterator, per call (us)    :", [f"{t / 100 * 1e6:.3f}" for t in totals2])

# try to repair it with setup: setup runs once per batch, not per iteration
holder = {"it": iter(ROWS)}


def bad_task_holder():
    return transform(holder["it"])


def reset_holder():
    holder["it"] = iter(ROWS)


totals3 = timeit.repeat(bad_task_holder, setup=reset_holder, number=100, repeat=5)
print("setup reset per batch, totals (ms):", [f"{t * 1e3:.4f}" for t in totals3])
print("setup reset per batch, per call(us):", [f"{t / 100 * 1e6:.3f}" for t in totals3])
print()

# ------------------------------------------------------------------ Q2
print("== repeatable variants ==")


def good_task():
    return transform(iter(ROWS))


def good_plain():
    return transform(ROWS)


def rebuild_rows():
    return tuple((f"ui.{i}", f" Label {i} ", i % 4 != 0) for i in range(N))


def rebuild_task():
    return transform(iter(rebuild_rows()))


def rebuild_task_plain():
    return transform(rebuild_rows())


assert good_task() == EXPECTED
assert good_plain() == EXPECTED
assert rebuild_task() == EXPECTED
assert rebuild_task_plain() == EXPECTED


def bench(label, fn, number=100, repeat=5):
    totals = timeit.repeat(fn, number=number, repeat=repeat)
    per = [t / number for t in totals]
    print(
        f"{label:<34} min={min(per) * 1e3:8.4f} ms  "
        f"med={statistics.median(per) * 1e3:8.4f} ms  "
        f"max={max(per) * 1e3:8.4f} ms"
    )
    return per


bench("good_task (iter(ROWS))", good_task)
bench("good_task (ROWS directly)", good_plain)
bench("build_rows only", rebuild_rows)
bench("rebuild + transform", rebuild_task)
bench("rebuild + transform (plain)", rebuild_task_plain)

it_cost = timeit.repeat(lambda: iter(ROWS), number=10000, repeat=5)
print(f"iter(ROWS) only: {min(it_cost) / 10000 * 1e9:.1f} ns")
