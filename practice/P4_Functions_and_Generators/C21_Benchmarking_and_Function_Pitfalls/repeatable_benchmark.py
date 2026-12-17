#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/7

import platform
import sys
import time
import timeit


# ==================================================
# 1. 准备固定输入：计时区间之外
# ==================================================

ROWS = tuple(
    (f"ui.{i}", f" Label {i} ", i % 4 != 0)
    for i in range(3000)
)


def transform(rows):
    return [
        (key, text.strip().lower())
        for key, text, enabled in rows
        if enabled
    ]


expected = transform(ROWS)

assert len(expected) == 2250
assert expected[0] == ("ui.1", "label 1")
assert expected[-1] == ("ui.2999", "label 2999")


# ==================================================
# 2. 错误示范：共享一次性 iterator
# ==================================================

shared = iter(ROWS)


def bad_task():
    return transform(shared)


bad_counts = [len(bad_task()) for _ in range(3)]

assert bad_counts == [2250, 0, 0]

print("Bad task output counts:", bad_counts)


# ==================================================
# 3. 修复：每次任务建立新的迭代器
# ==================================================

def good_task():
    # 每次调用重新获得 ROWS 的独立迭代状态
    # 创建迭代器的开销计入该次任务
    return transform(iter(ROWS))


assert good_task() == expected
assert good_task() == expected


# ==================================================
# 4. 明确的预热阶段：不计入测量
# ==================================================

warmup_calls = 3

for _ in range(warmup_calls):
    assert good_task() == expected


# ==================================================
# 5. 正式测量：每批 100 次，共 5 批
# ==================================================

number = 100
repeat_count = 5

raw_seconds = timeit.repeat(
    stmt=good_task,
    number=number,
    repeat=repeat_count
)

per_call_ms = [
    total / number * 1000
    for total in raw_seconds
]


# ==================================================
# 6. 结果报告：在全部计时结束后执行
# ==================================================

print("\n=== Environment ===")
print("Python:", sys.version)
print("Executable:", sys.executable)
print("Platform:", platform.platform())

clock = time.get_clock_info("perf_counter")
print("Clock:", clock.implementation)
print("Clock resolution (s):", clock.resolution)

print("\n=== Workload ===")
print("Input records:", len(ROWS))
print("Output records:", len(expected))
print("Warmup calls:", warmup_calls)
print("Number per batch:", number)
print("Repeat batches:", repeat_count)
print("Timed task calls:", number * repeat_count)

print("\n=== Raw timing results ===")

for index, total in enumerate(raw_seconds, start=1):
    print(f"Batch {index}: {total:.9f} s")

print("\n=== Normalized timing results ===")

for index, value in enumerate(per_call_ms, start=1):
    print(f"Batch {index}: {value:.6f} ms/call")

print(f"Minimum: {min(per_call_ms):.6f} ms/call")
print(f"Maximum: {max(per_call_ms):.6f} ms/call")

print("\nBenchmark completed.")
