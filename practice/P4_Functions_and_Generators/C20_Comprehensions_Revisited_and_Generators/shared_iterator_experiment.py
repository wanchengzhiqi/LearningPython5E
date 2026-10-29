import sys

print("sys.version   :", sys.version.replace("\n", " | "))
print("sys.executable:", sys.executable)
print()

# ---------- 原题 ----------
rows = [
    {"key": " Menu.Start ", "text": " Start ", "tags": ["ui"]},
    {"key": " Menu.Empty ", "text": "  ", "tags": []},
    {"key": " Menu.Quit ", "text": " Quit ", "tags": ["ui"]},
]


def normalize(records, events):
    for record in records:
        events.append(("read", record["key"]))
        if not isinstance(record["key"], str) or not isinstance(record["text"], str):
            raise TypeError("key and text must be strings")
        key = record["key"].strip().casefold()
        events.append(("clean", key))
        yield {
            "key": key,
            "text": record["text"].strip(),
            "tags": record["tags"],
        }


def nonblank(records, events):
    for record in records:
        events.append(("filter", record["key"]))
        if record["text"]:
            yield record


def streaming(records, events):
    return nonblank(normalize(records, events), events)


def keys(records):
    return [record["key"] for record in records]


upstream = iter(rows)
left = streaming(upstream, [])

head = next(left)                     # 共享游标越过 row0
right = streaming(iter(upstream), [])  # iter(迭代器) 是恒等，仍是同一个游标

print("A) iter(upstream) is upstream :", iter(upstream) is upstream)
print("   head['key']                :", head["key"])
print("B) 第一次打印:", keys(list(right)))
print("C) 第二次打印:", keys(list(left)))
print()

# ---------- 旁证1：iter() 对迭代器是恒等；对列表才新建游标 ----------
a = iter(rows)
b = iter(rows)
print("D) iter(rows) is iter(rows)   :", a is b)       # False：两个独立游标
print("   iter(a) is a               :", iter(a) is a)  # True：迭代器的 iter() 是恒等
print()

# ---------- 旁证2：两个独立 iter(rows) 才互不干扰 ----------
left2 = streaming(iter(rows), [])
right2 = streaming(iter(rows), [])
head2 = next(left2)                    # 只消耗 left2 自己的游标
print("E) 独立游标对照:")
print("   keys(list(right2)):", keys(list(right2)))   # right2 游标从 0 开始
print("   keys(list(left2)) :", keys(list(left2)))    # left2 剩两行
print()

# ---------- 旁证3：交错消费的饥饿现象 ----------
up3 = iter(rows)
l3 = streaming(up3, [])
r3 = streaming(iter(up3), [])
print("F) 交错消费:")
print("   next(l3)['key']:", next(l3)["key"])   # menu.start
print("   next(r3)['key']:", next(r3)["key"])   # 不是第二行！共享游标已被 l3 推过 row0，空行被滤掉 -> menu.quit
print("   keys(list(l3)):", keys(list(l3)))    # []
