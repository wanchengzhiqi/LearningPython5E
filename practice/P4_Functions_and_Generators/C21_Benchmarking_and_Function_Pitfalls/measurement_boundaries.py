#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/6

import platform
import sys
import time
import timeit


# ==================================================
# 1. 准备输入：不计入后面的任务计时
# ==================================================

ROWS = tuple(
    (f"ui.{i}", f" Label {i} ", i % 4 != 0)
    for i in range(3000)
)


def normalize(row):
    key, text, _enabled = row
    return key, text.strip().lower()


# 方案 A：列表推导式
def task_a(rows):
    return [normalize(row) for row in rows if row[2]]


# 方案 B：生成器表达式 + 完整物化
def task_b(rows):
    return list(normalize(row) for row in rows if row[2])


# ==================================================
# 2. 正确性核验：不计入计时
# ==================================================

expected = task_a(ROWS)

assert task_b(ROWS) == expected
assert len(expected) == 2250
assert expected[0] == ("ui.1", "label 1")
assert expected[-1] == ("ui.2999", "label 2999")


# ==================================================
# 3. perf_counter：各执行一次完整任务
# ==================================================

start = time.perf_counter()
result_a = task_a(ROWS)
end = time.perf_counter()

elapsed_a = end - start


start = time.perf_counter()
result_b = task_b(ROWS)
end = time.perf_counter()

elapsed_b = end - start

# 核验发生在计时结束之后
assert result_a == result_b == expected


# ==================================================
# 4. timeit：基本批量计时
# ==================================================

number = 100

total_a = timeit.timeit(
    lambda: task_a(ROWS),
    number=number
)

total_b = timeit.timeit(
    lambda: task_b(ROWS),
    number=number
)


# ==================================================
# 5. 记录环境及结果：不计入计时
# ==================================================

print(f"Python: {sys.version.split()[0]}")
print(f"Executable: {sys.executable}")
print(f"Platform: {platform.platform()}")

info = time.get_clock_info("perf_counter")

print(f"Clock: {info.implementation}")
print(f"Resolution (s): {info.resolution}")

print(f"Input count: {len(ROWS)}")
print(f"Output count: {len(expected)}")

print(f"A single (s): {elapsed_a:.9f}")
print(f"B single (s): {elapsed_b:.9f}")

print(f"A batch total (s; {number} calls): {total_a:.9f}")
print(f"B batch total (s; {number} calls): {total_b:.9f}")

print(f"A per call (s): {total_a / number:.9f}")
print(f"B per call (s): {total_b / number:.9f}")
