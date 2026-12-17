#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/27
import sys
import timeit

assert sys.version_info[:2] == (3, 14), f"请使用 Python 3.14 运行，当前: {sys.version}"

# 模拟当前脚本 / 交互式 Shell (__main__) 中定义的业务数据
external_rows = (("ui.0", " Label 0 ", True), ("ui.1", " Label 1 ", False))

# 1. 默认隔离：字符串 stmt 无法看到当前模块的 external_rows
try:
    timeit.timeit(stmt="len(external_rows)", number=1)
except NameError as exc:
    print("1. 默认隔离触发预期异常:", type(exc).__name__, "->", exc)

# 2. 同作用域共享：setup 中绑定的名字在 stmt 中直接可用
t_setup = timeit.Timer(
    stmt="len(local_rows)",
    setup="local_rows = (('ui.0', ' Label 0 ', True),)",
)
assert t_setup.timeit(number=10) >= 0.0
print("2. setup 与 stmt 共享同一函数局部作用域: 验证通过")

# 3. Python 3.5+ 标准库 API：用最小显式字典传入 globals
minimal_ns = {"rows": external_rows}
t_globals = timeit.Timer(stmt="len(rows)", globals=minimal_ns)
assert t_globals.timeit(number=10) >= 0.0
print("3. 通过最小显式 globals 注入名字: 验证通过")

# 4. 以下属性 (.src / .inner) 属于 CPython 标准库内部实现观察，非跨实现语言契约
print("\n=== 透视 CPython 生成的 inner 源码 ===")
print(t_setup.src.strip())
assert t_setup.inner.__globals__ is timeit.__dict__
assert t_globals.inner.__globals__ is minimal_ns
print("默认 Timer 的全局命名空间就是 timeit.__dict__:", t_setup.inner.__globals__ is timeit.__dict__)
print("传入 globals 后全局命名空间就是 minimal_ns:", t_globals.inner.__globals__ is minimal_ns)
