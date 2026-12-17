import sys

assert sys.version_info[:2] == (3, 14), f"请在 Python 3.14 运行，当前: {sys.version}"

# === 实验 A：复现原题 + 实证 pending 未完成绑定 + 演示直接重试的重复污染 ===
events = []


def convert(value):
    events.append(value)
    return int(value)


def process_with_probe(values, target):
    probe = {}
    try:
        pending = [convert(value) for value in values]
        target.extend(pending)
    finally:
        # 稳定语言语义：若右值抛异常中断，pending 从未被绑定，因此不在 locals() 中
        probe["pending_bound"] = "pending" in locals()
        print("  [探针] 离开 process 时 pending 是否已完成绑定:", probe["pending_bound"])
        assert probe["pending_bound"] is False


target = [99]
try:
    process_with_probe(["1", "bad", "3"], target)
except ValueError:
    pass

print("A1. 原题失败后输出 | target:", target, "| events:", events)
assert target == [99]
assert events == ["1", "bad"]


# 模拟用修复后的输入直接重试（此处不再触发异常，改用原 process 逻辑）
def process_plain(values, target):
    pending = [convert(value) for value in values]
    target.extend(pending)


process_plain(["1", "2", "3"], target)
print("A2. 直接重试后的状态 | target:", target, "| events(出现重复与脏记录):", events)
assert target == [99, 1, 2, 3]
assert events == ["1", "bad", "1", "2", "3"]


# === 实验 B：按契约重构的两种工程方案 ===
# 方案 B1（契约：events 仅记录成功提交批次 -> 纯准备 + 双容器同步提交，杜绝全局状态）
def process_atomic(values, target, event_log):
    pending_nums = []
    pending_events = []
    for value in values:
        num = int(value)  # 纯转换，失败时不碰任何外部容器
        pending_nums.append(num)
        pending_events.append(value)

    # 全部校验通过后才统一提交
    target.extend(pending_nums)
    event_log.extend(pending_events)


b1_target = [99]
b1_events = []
try:
    process_atomic(["1", "bad", "3"], b1_target, b1_events)
except ValueError:
    pass
assert b1_target == [99] and b1_events == []  # 失败时真正对两者零副作用

process_atomic(["1", "2", "3"], b1_target, b1_events)
assert b1_target == [99, 1, 2, 3] and b1_events == ["1", "2", "3"]
print("B1. 纯准备+统一提交重试后 | target:", b1_target, "| events:", b1_events)


# 方案 B2（契约：审计日志必须记录每次尝试 -> 显式注入 + 结构化状态区分重试）
def process_audited(values, target, audit_log, *, attempt_id):
    pending_nums = []
    for idx, value in enumerate(values):
        try:
            num = int(value)
        except ValueError as exc:
            audit_log.append(
                {"attempt": attempt_id, "index": idx, "value": value, "status": "failed", "error": str(exc)}
            )
            raise
        else:
            audit_log.append({"attempt": attempt_id, "index": idx, "value": value, "status": "parsed"})
            pending_nums.append(num)

    target.extend(pending_nums)


b2_target = [99]
b2_audit = []
try:
    process_audited(["1", "bad", "3"], b2_target, b2_audit, attempt_id=1)
except ValueError:
    pass
process_audited(["1", "2", "3"], b2_target, b2_audit, attempt_id=2)

assert b2_target == [99, 1, 2, 3]
assert len(b2_audit) == 5  # 2 条来自 attempt 1，3 条来自 attempt 2，界限清晰可审计
print("B2. 结构化审计重试后 | target:", b2_target, "| audit 条数:", len(b2_audit))
