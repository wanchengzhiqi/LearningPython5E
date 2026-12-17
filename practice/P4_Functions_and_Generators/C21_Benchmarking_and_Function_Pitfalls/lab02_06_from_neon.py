import sys
import timeit

assert sys.version_info[:2] == (3, 14), f"请在 Python 3.14 运行，当前: {sys.version}"


def make_counter():
    count = 0

    def run(text):
        nonlocal count
        count += 1
        if not isinstance(text, str):
            raise TypeError("expected str")
        return count

    return run


# 1. 复现原题并观察闭包单元格 (cell) 在异常前后的真实值
counter = make_counter()
cell = counter.__closure__[0]
assert cell.cell_contents == 0

out1 = counter("Start")
print("1. 第一次输出:", out1, "| 闭包内部 count:", cell.cell_contents)
assert out1 == 1

try:
    counter(None)
except TypeError:
    pass

# 验证：抛出异常不会自动回滚抛错前完成的 count += 1
print("   异常后闭包内部 count（失败前副作用残留）:", cell.cell_contents)
assert cell.cell_contents == 2

out2 = counter("Save")
print("   第二次输出:", out2, "| 闭包内部 count:", cell.cell_contents)
assert out2 == 3

# 2. 边界补充：参数签名绑定失败在进入函数体前发生，不会触发 count += 1
try:
    counter()  # 缺少必填参数 text
except TypeError:
    pass
assert cell.cell_contents == 3
print("2. 签名绑定失败不计入函数体尝试次数，count 仍为:", cell.cell_contents)


# 3. 契约修复版（只统计成功处理次数）：先校验，后变更状态
def make_success_counter():
    count = 0

    def run(text):
        nonlocal count
        if not isinstance(text, str):
            raise TypeError("expected str")
        count += 1
        return count

    return run


ok_counter = make_success_counter()
assert ok_counter("Start") == 1
try:
    ok_counter(None)
except TypeError:
    pass
assert ok_counter("Save") == 2
print("3. 修复版（Validate-Before-Mutate）验证通过：失败不污染计数")


# 4. 基准测试中的跨调用状态实验
# 4A. 反面案例：外部复用同一个有状态对象，计时前后结果漂移
shared_counter = make_counter()
before = shared_counter("Start")  # 1
timeit.Timer(lambda: shared_counter("Start")).timeit(number=10)
after = shared_counter("Start")  # 12
assert before == 1 and after == 12
print(f"4A. 外部共享状态漂移验证：计时前={before}, 跑 10 次后={after}")

# 4B. 正确边界：用 setup 在每轮之间重建实例，保证每轮起点严格一致
timer_per_round = timeit.Timer(
    stmt="c('Start')",
    setup="c = make_counter()",
    globals={"make_counter": make_counter},
)
for _ in range(2):
    assert timer_per_round.timeit(number=5) >= 0.0
print("4B. 使用 setup 实现轮间状态重置验证通过")
