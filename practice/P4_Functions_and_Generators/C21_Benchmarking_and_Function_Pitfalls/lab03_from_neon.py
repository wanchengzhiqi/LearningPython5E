#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/27
import timeit

# 反面演示：setup 准备了 2 条待清洗文本，但 stmt 原地 pop()，number=5 必然在第 3 次崩溃
try:
    timeit.timeit(
        stmt="pending.pop().strip().lower()",
        setup="pending = [' Label A ', ' Label B ']",
        number=5,
    )
except IndexError as exc:
    print("3. 工程陷阱验证（setup 每批次仅运行 1 次，不可原地消耗输入）:", type(exc).__name__, "->", exc)

# 正面工程实践：不可变输入 + 最小显式命名空间字典，既隔离污染又保持契约稳定
RAW_LABELS = (" Label A ", " Label B ")


def clean_batch(labels):
    return [text.strip().lower() for text in labels]


safe_ns = {"clean_batch": clean_batch, "RAW_LABELS": RAW_LABELS}
elapsed = timeit.timeit(stmt="clean_batch(RAW_LABELS)", globals=safe_ns, number=50)
assert elapsed >= 0.0
print("3. 正面实践验证通过（不可变输入 + 最小显式 globals），耗时(秒):", elapsed)
