"""Reproduce the two questions with Python 3.14.5.

Run:  py -3.14 timeit_lab.py
"""

import gc
import inspect
import statistics
import sys
import time
import timeit

N_ROWS = 3000


def build_rows():
    return tuple((f"ui.{i}", f" Label {i} ", i % 4 != 0) for i in range(N_ROWS))


ROWS = build_rows()


def normalize(row):
    key, text, _enabled = row
    return key, text.strip().lower()


def task_a(rows):
    return [normalize(row) for row in rows if row[2]]


def task_b(rows):
    return list(normalize(row) for row in rows if row[2])


def task_a_with_build():
    rows = build_rows()
    return task_a(rows)


def task_b_with_build():
    rows = build_rows()
    return task_b(rows)


expected = task_a(ROWS)
assert task_b(ROWS) == expected
assert len(expected) == 2250
assert expected[0] == ("ui.1", "label 1")
assert expected[-1] == ("ui.2999", "label 2999")


def per_run(fn, number, repeat=7):
    """Return the per-iteration times of `repeat` batches of `number` runs."""
    return [t / number for t in timeit.repeat(fn, number=number, repeat=repeat)]


def show(label, fn, number, repeat=7):
    per = per_run(fn, number, repeat)
    print(
        f"  {label:<28} n={number:<5} "
        f"min={min(per) * 1e3:8.4f} ms  med={statistics.median(per) * 1e3:8.4f} ms  "
        f"max={max(per) * 1e3:8.4f} ms"
    )
    return per


print("=" * 78)
print("environment")
print("  python       :", sys.version.replace("\n", " "))
print("  executable   :", sys.executable)
print("  perf_counter :", time.get_clock_info("perf_counter"))

print("=" * 78)
print("A. fair design: input built OUTSIDE the timed region (what the snippet does)")
a = show("task_a (listcomp)", lambda: task_a(ROWS), 200)
b = show("task_b (genexp+list)", lambda: task_b(ROWS), 200)
build = show("build_rows() only", build_rows, 200)
print(f"  task_b/task_a = {min(b) / min(a):.3f}")

print("=" * 78)
print("B. confounded design: build inside the timed region for ONE side only")
a2 = show("build + task_a", task_a_with_build, 200)
b2 = show("task_b only", lambda: task_b(ROWS), 200)
print(f"  (build+task_a)/task_b = {min(a2) / min(b2):.3f}  <-- not an A-vs-B number")
print(f"  build share of that timed region = {min(build) / min(a2):.1%}")

print("=" * 78)
print("C. end-to-end: both sides build their own input inside the timed region")
a3 = show("build + task_a", task_a_with_build, 200)
b3 = show("build + task_b", task_b_with_build, 200)
print(f"  task_b/task_a = {min(b3) / min(a3):.3f}")

print("=" * 78)
print("D. five independent batches of 100 runs (the 0.05 / 100 question)")
for k in range(5):
    total = timeit.timeit(lambda: task_a(ROWS), number=100)
    print(f"  batch {k + 1}: total={total:.6f} s   total/100={total / 100:.6f} s")

print("=" * 78)
print("E. per-execution spread: 200 individual perf_counter calls of task_a")
single = []
for _ in range(200):
    t0 = time.perf_counter()
    task_a(ROWS)
    single.append(time.perf_counter() - t0)
mean = statistics.mean(single)
print(f"  mean={mean * 1e3:.4f} ms  median={statistics.median(single) * 1e3:.4f} ms")
print(
    f"  min ={min(single) * 1e3:.4f} ms  max   ={max(single) * 1e3:.4f} ms  "
    f"max/min={max(single) / min(single):.2f}x"
)
print(f"  stdev={statistics.stdev(single) * 1e3:.4f} ms  CV={statistics.stdev(single) / mean:.1%}")
print("  first 10 (ms):", " ".join(f"{x * 1e3:.3f}" for x in single[:10]))
print(
    f"  min(first 50)={min(single[:50]) * 1e3:.4f} ms  "
    f"min(last 50)={min(single[-50:]) * 1e3:.4f} ms"
)

print("=" * 78)
print("F. is GC enabled inside the timed statement?")
seen = []


def probe():
    seen.append(gc.isenabled())


timeit.timeit(probe, number=5)
print("  gc.isenabled() inside stmt:", seen, " after timeit:", gc.isenabled())

print("=" * 78)
print("G. timeit loop-overhead floor")
none = per_run(lambda: None, 2000)
print(f"  lambda: None -> {min(none) * 1e9:.1f} ns/iteration")

print("=" * 78)
print("H. creating a generator does not run the filtering/normalizing")
g1 = per_run(lambda: (normalize(r) for r in ROWS if r[2]), 2000)
g2 = per_run(lambda: list(normalize(r) for r in ROWS if r[2]), 200)
print(f"  create genexp only : {min(g1) * 1e6:8.3f} us")
print(f"  consume into list  : {min(g2) * 1e3:8.4f} ms  (~{min(g2) / min(g1):.0f}x creation)")

print("=" * 78)
print("I. CPython 3.14.5 Lib/timeit.py facts")
print(timeit.template)
print(inspect.getsource(timeit.Timer.timeit))
src = inspect.getsource(timeit)
for ln, line in enumerate(src.splitlines(), 1):
    if "__timeit" in line or "gc.disable" in line:
        print(f"  {ln:4}: {line}")
