import dis
import gc
import sys
import timeit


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


sample_rows = (("ui.1", " Label 1 ", True), ("ui.2", " Label 2 ", False)) * 50

# 1. 验证环境与版本语义
print("Python version:", sys.version.split()[0])
assert sys.version_info[:2] == (3, 14), "请在 Python 3.14 环境下运行"

# 2. 验证 PEP 709 稳定语义：Python 3.12+ 列表推导式已内联，不再生成独立子代码对象
comp_sub_code_objects = [
    const for const in via_comp.__code__.co_consts if hasattr(const, "co_code")
]
print("via_comp 子代码对象数量 (PEP 709 内联后应为 0):", len(comp_sub_code_objects))
assert len(comp_sub_code_objects) == 0

# 3. 触发自适应解释器预热后，观察两者的核心追加指令差异
for _ in range(10):
    via_comp(sample_rows)
    via_for(sample_rows)

comp_opnames = [instr.opname for instr in dis.get_instructions(via_comp, adaptive=True)]
for_opnames = [instr.opname for instr in dis.get_instructions(via_for, adaptive=True)]

print("via_comp 是否包含专用 LIST_APPEND 指令:", "LIST_APPEND" in comp_opnames)
print("via_for 特化后的指令序列片段:", [op for op in for_opnames if "APPEND" in op or "CALL" in op])

# 4. 验证标准库 timeit 的稳定语义：计时期间默认关闭 GC
gc_states_during_timeit = []
timer = timeit.Timer(lambda: gc_states_during_timeit.append(gc.isenabled()))
print("计时前外部 GC 状态:", gc.isenabled())
timer.timeit(number=1)
print("timeit 内部执行时 GC 状态:", gc_states_during_timeit[0])
print("计时后外部恢复 GC 状态:", gc.isenabled())
assert gc_states_during_timeit[0] is False
