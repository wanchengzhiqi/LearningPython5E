#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/12/4
import sys


# ==================================================
# A. Recursion limits
# ==================================================

def count_missing_recursive(rows, index=0):
    if index == len(rows):
        return 0

    missing = int(not rows[index][1].strip())

    return missing + count_missing_recursive(
        rows,
        index + 1,
    )


def count_missing_iterative(rows):
    count = 0

    for _, text in rows:
        if not text.strip():
            count += 1

    return count


SMALL_ROWS = (
    ("menu.play", "Start"),
    ("menu.save", ""),
    ("menu.quit", "Quit"),
)

assert count_missing_recursive(SMALL_ROWS) == 1
assert count_missing_iterative(SMALL_ROWS) == 1

limit = sys.getrecursionlimit()

print("A. Recursion limit:", limit)
print("A. Small input: both correct")

# Limit experiment size to avoid excessive allocation
# when the interpreter has an unusually high limit.
if 0 < limit <= 5000:
    large_rows = (("menu.empty", ""),) * (limit + 10)

    assert count_missing_iterative(
        large_rows
    ) == len(large_rows)

    try:
        count_missing_recursive(large_rows)
    except RecursionError:
        print("A. Large recursive input: RecursionError")
    else:
        raise AssertionError(
            "Expected recursion depth failure"
        )
else:
    print("A. Large recursive test skipped")


# ==================================================
# B. Generator reuse and upstream state
# ==================================================

def iter_enabled(rows):
    for key, text, enabled in rows:
        if enabled:
            yield key, text.strip()


ROWS = (
    ("menu.play", " Start ", True),
    ("menu.save", " Save ", False),
    ("menu.quit", " Quit ", True),
)

EXPECTED = [
    ("menu.play", "Start"),
    ("menu.quit", "Quit"),
]

# Same generator object
stream = iter_enabled(ROWS)

assert list(stream) == EXPECTED
assert list(stream) == []

# New generators with reusable input
assert list(iter_enabled(ROWS)) == EXPECTED
assert list(iter_enabled(ROWS)) == EXPECTED

# New generators with shared one-shot input
source = iter(ROWS)

g1 = iter_enabled(source)
g2 = iter_enabled(source)

assert g1 is not g2
assert list(g1) == EXPECTED
assert list(g2) == []

print("B. Generator contracts verified")


# ==================================================
# C. Type annotations and runtime validation
# ==================================================

def repeat_text(text: str, times: int) -> str:
    return text * times


def repeat_text_checked(
    text: str,
    times: int,
) -> str:
    if not isinstance(text, str):
        raise TypeError("expected str")

    if (
        not isinstance(times, int)
        or isinstance(times, bool)
    ):
        raise TypeError("expected int, not bool")

    if times < 0:
        raise ValueError(
            "times must be non-negative"
        )

    return text * times


assert repeat_text("A", 3) == "AAA"

# Annotations alone do not reject this call
unchecked_result = repeat_text(10, 3)

assert unchecked_result == 30
assert type(unchecked_result) is int

assert repeat_text_checked("A", 3) == "AAA"

invalid_cases = (
    (10, 3, TypeError),
    ("A", True, TypeError),
    ("A", -1, ValueError),
)

for text, times, expected_error in invalid_cases:
    try:
        repeat_text_checked(text, times)
    except expected_error:
        pass
    else:
        raise AssertionError(
            f"Expected {expected_error.__name__}"
        )

print(
    "C. Unchecked result:",
    unchecked_result,
    type(unchecked_result).__name__,
)

print("C. Runtime validation verified")


# ==================================================
# D. Direct implementation and abstraction
# ==================================================

def normalize_direct(text):
    return text.strip().lower()


def apply_pipeline(text, operations):
    for operation in operations:
        text = operation(text)

    return text


OPERATIONS = (
    str.strip,
    str.lower,
)

samples = (
    " START ",
    " Save ",
    "",
)

for text in samples:
    assert normalize_direct(text) == apply_pipeline(
        text,
        OPERATIONS,
    )

# Demonstrate an actual capability of the abstraction
assert apply_pipeline(
    " Start ",
    (str.strip, str.upper),
) == "START"

print("D. Direct and pipeline results verified")

print("Python:", sys.version.split()[0])
print("Executable:", sys.executable)

print("All executed semantic checks passed.")
