from collections.abc import Iterator
import sys
import timeit

assert sys.version_info[:2] == (3, 14), f"请在 Python 3.14 运行，当前: {sys.version}"


def apply_pipeline(text, operations):
    for operation in operations:
        text = operation(text)
    return text


# 1. 复现原题：验证迭代器协议 (iter(it) is it) 与第二次调用静默空转
ops_once = iter((str.strip, str.lower))
assert isinstance(ops_once, Iterator)
assert iter(ops_once) is ops_once

a = apply_pipeline(" START ", ops_once)
b = apply_pipeline(" SAVE ", ops_once)
print("1. 原题两个输出:", repr(a), "|", repr(b))
assert a == "start"
assert b == " SAVE "


# 2. 演示反面基准陷阱：即使放进 timeit 的 setup，number > 1 时后续迭代依然全部空转
executed_counts = []


def make_counted_ops():
    def counted_strip(s):
        executed_counts[-1] += 1
        return s.strip()

    def counted_lower(s):
        executed_counts[-1] += 1
        return s.lower()

    return iter((counted_strip, counted_lower))


def run_broken_task(ops):
    executed_counts.append(0)
    return apply_pipeline(" SAVE ", ops)


broken_timer = timeit.Timer(
    stmt="run_broken_task(ops)",
    setup="ops = make_counted_ops()",
    globals={"run_broken_task": run_broken_task, "make_counted_ops": make_counted_ops},
)
broken_timer.timeit(number=4)
print("2. 反面实验（setup 中放一次性迭代器，number=4 时每次实际执行步骤数）:", executed_counts)
assert executed_counts == [2, 0, 0, 0]  # 第 1 次执行 2 步，后 3 次全空转！


# 3. 工程修复：方案 A（不可变可重复序列）与管线工厂冻结物化
OPERATIONS = (str.strip, str.lower)


def make_pipeline(operations):
    steps = tuple(operations)  # 构建时一次性冻结，即便传入迭代器也永久可复用

    def run(text: str) -> str:
        for step in steps:
            text = step(text)
        return text

    return run


# 即使传给工厂的是一次性迭代器，产出的管线函数也可无限次稳定复用
pipeline = make_pipeline(iter((str.strip, str.lower)))
for _ in range(3):
    assert apply_pipeline(" SAVE ", OPERATIONS) == "save"
    assert pipeline(" SAVE ") == "save"

# 4. 正确基准验证：连续预热断言 + 计时后断言 + 步数核验
good_counts = []


def make_reusable_counted_ops():
    def counted_strip(s):
        good_counts[-1] += 1
        return s.strip()

    def counted_lower(s):
        good_counts[-1] += 1
        return s.lower()

    return (counted_strip, counted_lower)  # 可重复遍历的 tuple


REUSABLE_COUNTED = make_reusable_counted_ops()


def run_valid_task():
    good_counts.append(0)
    return apply_pipeline(" SAVE ", REUSABLE_COUNTED)


for _ in range(2):  # 连续预热断言：直接杜绝一次性状态混入
    assert run_valid_task() == "save"

good_counts.clear()
timeit.Timer(run_valid_task).timeit(number=4)
assert run_valid_task() == "save"  # 计时后再次核验
print("3. 正面实验（可重复 tuple，number=4 + 计时后校验，每次执行步骤数）:", good_counts)
assert good_counts == [2, 2, 2, 2, 2]
