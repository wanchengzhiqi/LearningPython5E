#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/5

import platform
import sys

ROWS = (
    ("menu.play", "  Start  ", True),
    ("menu.quit", " Quit ", False),
    ("menu.save", "  Save  ", True),
)


def normalize(row):
    key, text, enabled = row
    return (key, text.strip().lower())


# 方案 A：列表推导式
def via_list(rows):
    return [normalize(row) for row in rows if row[2]]


# 方案 B：生成器表达式
def via_gen(rows):
    return (normalize(row) for row in rows if row[2])


# 两个待比较的完整任务入口
def task_a():
    return via_list(ROWS)


def task_b():
    return list(via_gen(ROWS))


expected = [
    ("menu.play", "start"),
    ("menu.save", "save"),
]

# 先验证功能正确性
assert task_a() == task_b() == expected

print("task_a:", task_a())
print("task_b:", task_b())

# 展示错误比较方式的本质差异
g = via_gen(ROWS)

print("created:", type(g).__name__)
print("first consumption:", list(g))
print("second consumption:", list(g))


# 观察副作用发生的时点
trace = []


def observed_normalize(row):
    trace.append(row[0])
    return normalize(row)


list_result = [
    observed_normalize(row)
    for row in ROWS
    if row[2]
]

print("eager trace:", trace)

trace.clear()

gen_result = (
    observed_normalize(row)
    for row in ROWS
    if row[2]
)

print("lazy creation trace:", trace)

assert list_result == list(gen_result)

print("lazy consumption trace:", trace)


# 环境记录：不属于计时任务
print("python:", sys.version.split()[0])
print("executable:", sys.executable)
print("platform:", platform.platform())
