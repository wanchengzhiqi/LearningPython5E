#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/12

import platform
import statistics
import sys
import timeit

N = 3000
NUMBER = 60
ROUNDS = 6

ROWS = tuple(
    (f"ui.{i}", f" Label {i} ", i % 4 != 0)
    for i in range(N)
)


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


# 正确性证据：计时前
expected = task_comp()

assert len(expected) == 2250
assert task_for() == expected

# 有限预热
for task in (task_comp, task_for):
    for _ in range(2):
        assert task() == expected


# 建立计时器
timers = {
    "comp": timeit.Timer(task_comp),
    "for": timeit.Timer(task_for),
}

samples = {"comp": [], "for": []}


# 交替测量顺序
for round_no in range(ROUNDS):
    if round_no % 2 == 0:
        order = ("comp", "for")
    else:
        order = ("for", "comp")

    for name in order:
        elapsed = timers[name].timeit(
            number=NUMBER
        )
        samples[name].append(elapsed)


# 计时后再次核验
assert task_comp() == expected
assert task_for() == expected


# 输出结构化证据
print("=== Environment ===")
print("Python:", sys.version.split()[0])
print("Executable:", sys.executable)
print("Platform:", platform.platform())

print("\n=== Contract ===")
print("Input:", N)
print("Output:", len(expected))
print("Boundary: prepared input -> full list")
print("Input construction: excluded")
print("Output materialization: included")

print("\n=== Protocol ===")
print("Number:", NUMBER)
print("Rounds:", ROUNDS)
print("Order: alternating AB / BA")
print("GC: timeit default")

for name, totals in samples.items():
    per_call_ms = [
        t / NUMBER * 1000
        for t in totals
    ]

    print(f"\n=== {name} ===")
    print("Raw batch seconds:", totals)
    print("Per-batch ms/call:", per_call_ms)

    print("Min:", min(per_call_ms))
    print("Median:", statistics.median(per_call_ms))
    print(
        "Max/min:",
        max(per_call_ms) / min(per_call_ms)
    )


# 比值仅表示本次观测
comp_min = min(samples["comp"]) / NUMBER
for_min = min(samples["for"]) / NUMBER

print("\n=== Observed ratio ===")
print("for / comp:", for_min / comp_min)
print("No unconditional winner inferred.")
