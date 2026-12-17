#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29


def adder(*args):
    total = args[0] if args else 0
    for arg in args[1:]:
        total += arg
    return total
