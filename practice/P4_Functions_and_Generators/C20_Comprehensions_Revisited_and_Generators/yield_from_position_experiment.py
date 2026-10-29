import sys

print("sys.version   :", sys.version.replace("\n", " | "))
print("sys.executable:", sys.executable)
print()


# ---------- 原题 ----------
def child(label, records, events):
    events.append((label, "start"))
    for record in records:
        events.append((label, "yield", record["key"]))
        yield record
        events.append((label, "resume"))
    events.append((label, "end"))


def combined(first, second, events):
    events.append(("outer", "start"))

    yield from child("A", first, events)
    events.append(("outer", "after-A"))

    yield from child("empty", [], events)
    events.append(("outer", "after-empty"))

    yield from child("B", second, events)
    events.append(("outer", "end"))


first = [
    {"key": "menu.start"},
    {"key": "menu.settings"},
]
second = [{"key": "menu.quit"}]
events = []
stream = combined(first, second, events)

next(stream)
print("A) 第一次推进后 events:")
for e in events:
    print("   ", e)

second_item = next(stream)
print("B) second_item['key']:", second_item["key"])
print("C) 第二次推进后 events:")
for e in events:
    print("   ", e)

print("D) ('outer','after-A') 已入日志:", ("outer", "after-A") in events)
print("   ('B','start')      已入日志:", ("B", "start") in events)
print("   ('A','end')        已入日志:", ("A", "end") in events)
print("   second_item is first[1]   :", second_item is first[1])
print()

# ---------- 边界：第三次推进会“爆发式”跨过多个非 yield 阶段 ----------
third = next(stream)
print("E) 第三次推进返回:", third)
print("   第三次推进后 events:")
for e in events:
    print("   ", e)
print()

# ---------- 收尾：第四次推进耗尽 ----------
try:
    next(stream)
except StopIteration:
    pass
print("F) 第四次推进后 events:")
for e in events:
    print("   ", e)
