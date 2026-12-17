#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/12/7
import platform
import sys
import time
import timeit


# ==================================================
# 1. Experiment configuration
# ==================================================

N = 3000
NUMBER = 60
ROUNDS = 6

if not __debug__:
    raise RuntimeError(
        "Run this experiment without -O"
    )


# ==================================================
# 2. Prepared input and explicit contract
# ==================================================

BASE = (
    ("menu.old", "old"),
)

ROWS = tuple(
    (f"ui.{i}", f" Label {i} ", i % 4 != 0)
    for i in range(N)
)

BAD_ROWS = (
    ("menu.play", " Start ", True),
    ("menu.save", None, True),
    ("menu.quit", " Quit ", True),
)


def normalize(row):
    key, text, _enabled = row

    if type(text) is not str:
        raise TypeError("expected string text")

    return key, text.strip().lower()


# ==================================================
# 3. Candidate implementations
# ==================================================

def append_direct(rows, target):
    for row in rows:
        if row[2]:
            target.append(normalize(row))


def append_staged_comp(rows, target):
    pending = [
        normalize(row)
        for row in rows
        if row[2]
    ]

    target.extend(pending)


def append_staged_gen(rows, target):
    pending = list(
        normalize(row)
        for row in rows
        if row[2]
    )

    target.extend(pending)


# ==================================================
# 4. Failure contract checks
# ==================================================

def failure_state(fn):
    target = list(BASE)

    try:
        fn(BAD_ROWS, target)

    except TypeError as exc:
        assert str(exc) == "expected string text"

    else:
        raise AssertionError("Expected TypeError")

    return target


direct_after = failure_state(append_direct)
comp_after = failure_state(append_staged_comp)
gen_after = failure_state(append_staged_gen)

assert direct_after == [
    ("menu.old", "old"),
    ("menu.play", "start"),
]

assert comp_after == list(BASE)
assert gen_after == list(BASE)

print("Direct failure:", direct_after)
print("Comp failure:", comp_after)
print("Gen failure:", gen_after)

print("Direct: excluded by failure contract")
print("Comp and gen: eligible candidates")


# ==================================================
# 5. Independent expected output
# ==================================================

EXPECTED = [
    *BASE,
    *(
        (f"ui.{i}", f"label {i}")
        for i in range(N)
        if i % 4 != 0
    ),
]

assert len(EXPECTED) == 2251


# ==================================================
# 6. Additional bounded correctness checks
# ==================================================

for fn in (
    append_direct,
    append_staged_comp,
    append_staged_gen,
):
    target = list(BASE)
    alias = target

    result = fn(ROWS, target)

    assert result is None
    assert target is alias
    assert alias == EXPECTED


for fn in (
    append_staged_comp,
    append_staged_gen,
):
    for rows in (
        (),
        (("ignored", None, False),),
    ):
        target = list(BASE)

        fn(rows, target)

        assert target == list(BASE)


# ==================================================
# 7. Timed tasks with fresh target state
# ==================================================

def task_comp():
    target = list(BASE)

    append_staged_comp(ROWS, target)

    return target


def task_gen():
    target = list(BASE)

    append_staged_gen(ROWS, target)

    return target


# ==================================================
# 8. Correctness checks and explicit warmup
# ==================================================

for task in (task_comp, task_gen):
    a = task()
    b = task()

    assert a == b == EXPECTED
    assert a is not b

    for _ in range(2):
        task()


# ==================================================
# 9. Repeated measurements
# ==================================================

timers = {
    "comp": timeit.Timer(task_comp),
    "gen": timeit.Timer(task_gen),
}

samples = {
    "comp": [],
    "gen": [],
}

for round_no in range(ROUNDS):
    if round_no % 2 == 0:
        order = ("comp", "gen")
    else:
        order = ("gen", "comp")

    for name in order:
        total = timers[name].timeit(
            number=NUMBER
        )

        samples[name].append(total)


# ==================================================
# 10. Post-measurement correctness checks
# ==================================================

assert task_comp() == EXPECTED
assert task_gen() == EXPECTED

assert all(
    len(totals) == ROUNDS
    for totals in samples.values()
)


# ==================================================
# 11. Evidence report
# ==================================================

print("\n=== Environment ===")

print("Python:", sys.version)
print("Executable:", sys.executable)
print("Implementation:", platform.python_implementation())
print("Platform:", platform.platform())

clock = time.get_clock_info("perf_counter")

print("Clock:", clock.implementation)
print("Clock resolution (s):", clock.resolution)

print("\n=== Contract ===")

print("Input records:", len(ROWS))
print("Enabled records:", len(EXPECTED) - len(BASE))
print("Initial target length:", len(BASE))
print("Final target length:", len(EXPECTED))

print("Input construction: excluded")
print("Fresh target construction: included")
print("Validation: included")
print("Complete staging: included")
print("Final target extension: included")
print("Correctness checks: excluded")
print("Reporting: excluded")

print("\n=== Measurement protocol ===")

print("Number per batch:", NUMBER)
print("Batches per candidate:", ROUNDS)
print("Timed calls per candidate:", NUMBER * ROUNDS)
print("Explicit warmup calls per candidate:", 2)
print("Order: alternating AB / BA")
print("GC: timeit default")

for name, totals in samples.items():
    per_call_ms = [
        total / NUMBER * 1000
        for total in totals
    ]

    print(f"\n=== {name} ===")

    print("Raw batch seconds:", totals)
    print("Per-batch ms/call:", per_call_ms)
    print("Minimum ms/call:", min(per_call_ms))
    print("Maximum ms/call:", max(per_call_ms))

    print(
        "Observed max/min:",
        max(per_call_ms) / min(per_call_ms),
    )

print("\nAll semantic checks passed.")
print("No unconditional performance winner inferred.")
