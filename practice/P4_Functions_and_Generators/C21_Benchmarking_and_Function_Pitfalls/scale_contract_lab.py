"""Contract and scaling lab for the prepared/built benchmark.

Run:  py -3.14 scale_contract_lab.py
"""

import statistics
import sys
import timeit

N = 3000
NUMBER = 60
REPEAT = 5


def make_rows(n):
    return tuple((f"ui.{i}", f" Label {i} ", i % 4 != 0) for i in range(n))


def normalize(row):
    key, text, _enabled = row
    return key, text.strip().lower()


def by_comprehension(rows):
    return [normalize(row) for row in rows if row[2]]


def by_for_loop(rows):
    output = []
    for row in rows:
        if row[2]:
            output.append(normalize(row))
    return output


def show(label, totals, number):
    per = [t / number * 1e3 for t in totals]
    print(
        f"  {label:<22} min={min(per):7.4f} ms  med={statistics.median(per):7.4f} ms  "
        f"max={max(per):7.4f} ms  max/min={max(per) / min(per):4.2f}x"
    )
    return min(per), statistics.median(per)


print("python:", sys.version.split()[0], "|", sys.executable)
print("=" * 78)
print("1. the snippet's protocol: NUMBER=60, REPEAT=5")

ROWS = make_rows(N)
EXPECTED = by_comprehension(ROWS)
assert by_for_loop(ROWS) == EXPECTED
assert len(EXPECTED) == 2250


def prepared_comp():
    return by_comprehension(ROWS)


def prepared_for():
    return by_for_loop(ROWS)


def build_comp():
    return by_comprehension(make_rows(N))


def build_for():
    return by_for_loop(make_rows(N))


TASKS = (
    ("P / comprehension", prepared_comp),
    ("P / for loop", prepared_for),
    ("E / comprehension", build_comp),
    ("E / for loop", build_for),
)

for _, task in TASKS:
    assert task() == EXPECTED
    for _ in range(2):
        task()

samples = {}
for label, task in TASKS:
    samples[label] = timeit.repeat(task, number=NUMBER, repeat=REPEAT)

for label, totals in samples.items():
    show(label, totals, NUMBER)

pc = samples["P / comprehension"]
pf = samples["P / for loop"]
ec = samples["E / comprehension"]
ef = samples["E / for loop"]
print(f"  P: min(for)/min(comp) = {min(pf) / min(pc):.3f}   med ratio = {statistics.median(pf) / statistics.median(pc):.3f}")
print(f"  E: min(for)/min(comp) = {min(ef) / min(ec):.3f}   med ratio = {statistics.median(ef) / statistics.median(ec):.3f}")

print("=" * 78)
print("2. size sweep (P contract: input prebuilt, min of 5 batches)")

SIZES = [
    (0, 20000), (1, 20000), (10, 10000), (100, 2000),
    (1000, 300), (3000, 200), (10000, 50), (30000, 10), (100000, 3),
]

for n, number in SIZES:
    rows = make_rows(n)
    expected = by_comprehension(rows)
    assert by_for_loop(rows) == expected
    for _ in range(3):
        by_comprehension(rows)
        by_for_loop(rows)
    tc = timeit.repeat(lambda: by_comprehension(rows), number=number, repeat=5)
    tf = timeit.repeat(lambda: by_for_loop(rows), number=number, repeat=5)
    c = min(tc) / number
    f = min(tf) / number
    print(
        f"  n={n:<7} number={number:<6} comp={c * 1e6:9.3f} us  "
        f"for={f * 1e6:9.3f} us  for/comp={f / c:5.3f}"
    )

print("=" * 78)
print("3. hit-rate sweep at n=3000 (P contract)")


def make_rows_pct(n, pct):
    return tuple((f"ui.{i}", f" Label {i} ", (i % 100) < pct) for i in range(n))


for pct in (0, 25, 50, 75, 100):
    rows = make_rows_pct(N, pct)
    expected = by_comprehension(rows)
    assert by_for_loop(rows) == expected
    for _ in range(3):
        by_comprehension(rows)
        by_for_loop(rows)
    tc = timeit.repeat(lambda: by_comprehension(rows), number=200, repeat=5)
    tf = timeit.repeat(lambda: by_for_loop(rows), number=200, repeat=5)
    c = min(tc) / 200
    f = min(tf) / 200
    print(
        f"  enabled={pct:3d}%  hits={len(expected):5d}  comp={c * 1e3:7.4f} ms  "
        f"for={f * 1e3:7.4f} ms  for/comp={f / c:5.3f}"
    )

print("=" * 78)
print("4. protocol sensitivity for P at n=3000")

for number in (60, 200, 800):
    tc = timeit.repeat(prepared_comp, number=number, repeat=5)
    tf = timeit.repeat(prepared_for, number=number, repeat=5)
    c = min(tc) / number
    f = min(tf) / number
    print(
        f"  number={number:<4} comp={c * 1e3:7.4f} ms  for={f * 1e3:7.4f} ms  "
        f"for/comp={f / c:5.3f}  spread(comp)={max(tc) / min(tc):.2f}x"
    )

print("=" * 78)
print("5. Q1 analogy: two contract-compliant APIs, one needs a full copy")

ROWS_BEFORE = ROWS


def api_a_copy_then_filter(rows):
    working = list(rows)                      # full copy needed to preserve input
    kept = [r for r in working if r[2]]
    return [(k, t.strip().lower()) for k, t, e in kept]


def api_b_build_new(rows):
    return [(k, t.strip().lower()) for k, t, e in rows if e]


def api_b_forced_copy(rows):
    working = list(rows)                      # artificial, not required by B
    return [(k, t.strip().lower()) for k, t, e in working if e]


assert api_a_copy_then_filter(ROWS) == EXPECTED
assert api_b_build_new(ROWS) == EXPECTED
assert api_b_forced_copy(ROWS) == EXPECTED
assert ROWS == ROWS_BEFORE

for fn, label in (
    (api_a_copy_then_filter, "A: copy + filter"),
    (api_b_build_new, "B: build new"),
    (api_b_forced_copy, "B forced: copy + build"),
):
    for _ in range(3):
        fn(ROWS)
    totals = timeit.repeat(lambda: fn(ROWS), number=200, repeat=5)
    c = min(totals) / 200
    print(f"  {label:<24} {c * 1e3:7.4f} ms   (output ok, input unchanged)")
