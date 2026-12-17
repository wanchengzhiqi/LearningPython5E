#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/10

import platform
import sys
import timeit

N = 3000
NUMBER = 60
REPEAT = 5


# ==================================================
# 1. 统一的合成输入与转换规则
# ==================================================

def make_rows(n):
    return tuple(
        (f"ui.{i}", f" Label {i} ", i % 4 != 0)
        for i in range(n)
    )


def normalize(row):
    key, text, _enabled = row
    return key, text.strip().lower()


# ==================================================
# 2. 两种实现：相同任务合同
# ==================================================

def by_comprehension(rows):
    return [
        normalize(row)
        for row in rows
        if row[2]
    ]


def by_for_loop(rows):
    output = []

    for row in rows:
        if row[2]:
            output.append(normalize(row))

    return output


# ==================================================
# 3. 准备输入与正确性证据
# ==================================================

ROWS = make_rows(N)
EXPECTED = by_comprehension(ROWS)

assert len(EXPECTED) == 2250
assert EXPECTED[0] == ("ui.1", "label 1")
assert EXPECTED[-1] == ("ui.2999", "label 2999")


# ==================================================
# 4. P：预构建输入，不计构建成本
# ==================================================

def prepared_comp():
    return by_comprehension(ROWS)


def prepared_for():
    return by_for_loop(ROWS)


# ==================================================
# 5. E：每次任务包含输入构建
# ==================================================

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


# ==================================================
# 6. 正确性核验与有限预热
# ==================================================

for _, task in TASKS:
    assert task() == EXPECTED

    for _ in range(2):
        task()


# ==================================================
# 7. 统一测量：记录原始批次结果
# ==================================================

samples = {}

for label, task in TASKS:
    samples[label] = timeit.repeat(
        stmt=task,
        number=NUMBER,
        repeat=REPEAT
    )


# ==================================================
# 8. 实验报告：在计时完成后输出
# ==================================================

print("Python:", sys.version.split()[0])
print("Executable:", sys.executable)
print("Platform:", platform.platform())

print("Input:", len(ROWS))
print("Output:", len(EXPECTED))
print("Number:", NUMBER)
print("Repeat:", REPEAT)
print("Warmup calls per task:", 2)

for label, raw in samples.items():
    normalized = [
        total / NUMBER * 1000
        for total in raw
    ]

    print(f"\n=== {label} ===")
    print("Raw batch seconds:", raw)

    for index, value in enumerate(normalized, 1):
        print(
            f"Batch {index}: "
            f"{value:.6f} ms/call"
        )

    print(
        "Best observed batch mean:",
        f"{min(normalized):.6f} ms/call"
    )
