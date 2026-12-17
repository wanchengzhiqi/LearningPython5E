#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29
from timeit import repeat


def rev1(S):
    if len(S) == 1:
        return S
    else:
        return S[-1] + rev1(S[:-1])


def rev2(S):
    return S[::-1]


def rev3(S):
    return "".join(reversed(S))


if __name__ == '__main__':
    for test in (rev1, rev2, rev3):
        print(test.__name__, min(repeat(lambda: test("The quick brown fox jumps over the lazy dog"), repeat=5, number=10000)))
