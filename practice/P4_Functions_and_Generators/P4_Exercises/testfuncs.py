#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29


def f1(a, b): print(a, b)  # Normal args


def f2(a, *b): print(a, b)  # Positional collectors


def f3(a, **b): print(a, b)  # Keyword collectors


def f4(a, *b, **c): print(a, b, c)  # Mixed modes


def f5(a, b=2, c=3): print(a, b, c)  # Defaults


def f6(a, b=2, *c): print(a, b, c)  # Defaults and positional collector


if __name__ == '__main__':
    f1(1, 2)
    f1(b=2, a=1)
    f2(1, 2, 3)
    f3(1, x=2, y=3)
    f4(1, 2, 3, x=2, y=3)
    f5(1)
    f5(1, 4)
    f6(1)
    f6(1, 3, 4)
