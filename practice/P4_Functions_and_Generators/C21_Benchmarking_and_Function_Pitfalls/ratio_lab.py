"""How stable is a 'fastest batch' ratio?  Run: py -3.14 ratio_lab.py"""

import platform
import statistics
import sys
import timeit

N = 3000
NUMBER = 60
ROUNDS = 6

ROWS = tuple((f"ui.{i}", f" Label {i} ", i % 4 != 0) for i in range(N))


def normalize(row):
    key, text, _enabled = row
    return key, text.strip().lower()


def via_comp(rows):
    return [normalize(r) for r in rows if r[2]]


def via_for(rows):
    result = []
    for row in rows:
        if row[2]:
            result.append(normalize(row))
    return result


def task_comp():
    return via_comp(ROWS)


def task_for():
    return via_for(ROWS)


expected = task_comp()
assert len(expected) == 2250
assert task_for() == expected
for task in (task_comp, task_for):
    for _ in range(2):
        assert task() == expected

print("python:", sys.version.split()[0], "|", platform.platform())


def one_experiment():
    timers = {"comp": timeit.Timer(task_comp), "for": timeit.Timer(task_for)}
    samples = {"comp": [], "for": []}
    for round_no in range(ROUNDS):
        order = ("comp", "for") if round_no % 2 == 0 else ("for", "comp")
        for name in order:
            samples[name].append(timers[name].timeit(number=NUMBER))
    return samples


samples = one_experiment()
comp = [t / NUMBER for t in samples["comp"]]
for_ = [t / NUMBER for t in samples["for"]]

for name, per in (("comp", comp), ("for", for_)):
    ms = [x * 1e3 for x in per]
    print(
        f"{name:<4} per-call ms: " + " ".join(f"{x:7.4f}" for x in ms)
    )
    print(
        f"     min={min(ms):.4f} med={statistics.median(ms):.4f} "
        f"max={max(ms):.4f} spread={max(ms) / min(ms):.2f}x"
    )

print("min ratio for/comp    :", f"{min(for_) / min(comp):.4f}")
print("median ratio for/comp :", f"{statistics.median(for_) / statistics.median(comp):.4f}")
print("per-round for/comp    :", " ".join(f"{f / c:.4f}" for c, f in zip(comp, for_)))
print(
    "paired ratio mean/med :",
    f"{statistics.mean([f / c for c, f in zip(comp, for_)]):.4f}",
    f"{statistics.median([f / c for c, f in zip(comp, for_)]):.4f}",
)
print()

print("=== repeat the whole protocol 10 times ===")
min_ratios = []
med_ratios = []
for k in range(10):
    s = one_experiment()
    c = [t / NUMBER for t in s["comp"]]
    f = [t / NUMBER for t in s["for"]]
    min_ratios.append(min(f) / min(c))
    med_ratios.append(statistics.median(f) / statistics.median(c))

print("min ratios    :", " ".join(f"{x:.4f}" for x in min_ratios))
print(
    "min ratio mean/min/max:",
    f"{statistics.mean(min_ratios):.4f}",
    f"{min(min_ratios):.4f}",
    f"{max(min_ratios):.4f}",
)
print("median ratios :", " ".join(f"{x:.4f}" for x in med_ratios))
print(
    "median ratio mean/min/max:",
    f"{statistics.mean(med_ratios):.4f}",
    f"{min(med_ratios):.4f}",
    f"{max(med_ratios):.4f}",
)
