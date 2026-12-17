#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/12/1

# ==================================================
# A. Ownership and returned references
# ==================================================

def make_registry():
    records = [
        {"key": "menu.play", "text": "Start"}
    ]

    def read_shared():
        return list(records)

    def read_snapshot():
        return [record.copy() for record in records]

    return read_shared, read_snapshot


read_shared, read_snapshot = make_registry()

a = read_shared()
a[0]["text"] = "Changed"

assert read_shared()[0]["text"] == "Changed"

b = read_snapshot()
b[0]["text"] = "Local"

assert read_shared()[0]["text"] == "Changed"

print("A. Registry:", read_shared())


# ==================================================
# B. Direct mutation versus staged commit
# ==================================================

ROWS = (
    ("menu.play", " Start "),
    ("menu.save", None),
    ("menu.quit", " Quit "),
)

BASE = [("menu.old", "old")]


def normalize(row):
    key, text = row

    if not isinstance(key, str):
        raise TypeError("expected string key")

    if not isinstance(text, str):
        raise TypeError("expected string text")

    return key, text.strip().lower()


def append_direct(rows, target):
    for row in rows:
        target.append(normalize(row))


def append_staged(rows, target):
    pending = [
        normalize(row)
        for row in rows
    ]

    target.extend(pending)


direct_target = BASE.copy()
staged_target = BASE.copy()

for fn, target in (
    (append_direct, direct_target),
    (append_staged, staged_target),
):
    try:
        fn(ROWS, target)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError")

assert direct_target == [
    ("menu.old", "old"),
    ("menu.play", "start"),
]

assert staged_target == BASE


# Also verify the successful path
VALID_ROWS = (
    ("menu.play", " Start "),
    ("menu.save", " Save "),
)

success_a = BASE.copy()
success_b = BASE.copy()

append_direct(VALID_ROWS, success_a)
append_staged(VALID_ROWS, success_b)

assert success_a == success_b == [
    ("menu.old", "old"),
    ("menu.play", "start"),
    ("menu.save", "save"),
]

print("B. Direct failure:", direct_target)
print("B. Staged failure:", staged_target)


# ==================================================
# C. Partial delivery and failed assignment
# ==================================================

def stream_normalized(rows):
    for row in rows:
        yield normalize(row)


result = ["previous"]

try:
    result = list(stream_normalized(ROWS))
except TypeError:
    pass
else:
    raise AssertionError("Expected TypeError")

assert result == ["previous"]

print("C. Failed assignment:", result)


g = stream_normalized(ROWS)

first = next(g)

assert first == ("menu.play", "start")

print("C. First delivered:", first)

try:
    next(g)
except TypeError:
    print("C. Stream failed")
else:
    raise AssertionError("Expected TypeError")

remaining = list(g)

assert remaining == []

print("C. Remaining:", remaining)

print("All semantic checks passed.")
