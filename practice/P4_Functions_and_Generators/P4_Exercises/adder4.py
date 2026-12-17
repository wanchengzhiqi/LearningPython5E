#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29


def adder(**kwargs):
    values = list(kwargs.values())
    total = values[0] if values else 0
    for value in values[1:]:
        total += value
    return total


print(adder(a=1, b=2, c=3), adder(a='aa', b='bb', c='cc'))
