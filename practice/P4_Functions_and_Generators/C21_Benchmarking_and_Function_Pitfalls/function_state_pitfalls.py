#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/30

# ==================================================
# A. Mutable default arguments
# ==================================================

ROWS_A = (("menu.play", ""),)
ROWS_B = (("menu.save", ""),)


def bad_collect(rows, issues=[]):
    for key, text in rows:
        if not text.strip():
            issues.append(key)

    return issues


def good_collect(rows, issues=None):
    if issues is None:
        issues = []

    for key, text in rows:
        if not text.strip():
            issues.append(key)

    return issues


a = bad_collect(ROWS_A)
b = bad_collect(ROWS_B)

assert a is b
assert a == ["menu.play", "menu.save"]

x = good_collect(ROWS_A)
y = good_collect(ROWS_B)

assert x is not y
assert x == ["menu.play"]
assert y == ["menu.save"]

external = []
result = good_collect(ROWS_A, external)

assert result is external
assert external == ["menu.play"]

print("A. Shared default:", a)
print("A. Independent results:", x, y)
print("A. Explicit shared result:", external)


# ==================================================
# B. Late binding
# ==================================================

PREFIXES = ("menu.", "dialog.", "system.")


def bad_make_checks():
    return [
        lambda key: key.startswith(prefix)
        for prefix in PREFIXES
    ]


def make_check(prefix):
    def check(key):
        return key.startswith(prefix)

    return check


def good_make_checks():
    return [
        make_check(prefix)
        for prefix in PREFIXES
    ]


bad_checks = bad_make_checks()
good_checks = good_make_checks()

assert bad_checks[0] is not bad_checks[1]

bad_results = [
    check("menu.play") for check in bad_checks
]

good_results = [
    check("menu.play") for check in good_checks
]

assert bad_results == [False, False, False]
assert good_results == [True, False, False]

print("B. Late binding:", bad_results)
print("B. Independent bindings:", good_results)


# ==================================================
# C. Intentional persistent state
# ==================================================

def make_auditor():
    checked = 0

    def audit(text):
        nonlocal checked

        checked += 1

        return checked, bool(text.strip())

    return audit


audit_a = make_auditor()
audit_b = make_auditor()

assert audit_a("Start") == (1, True)
assert audit_a("") == (2, False)
assert audit_b("Save") == (1, True)

alias = audit_a

assert alias is audit_a
assert alias("Quit") == (3, True)

print("C. Auditor A:", audit_a("Options"))
print("C. Auditor B:", audit_b("Continue"))

print("All semantic checks passed.")
