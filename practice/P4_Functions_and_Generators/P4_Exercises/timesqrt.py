#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29
import sys
import P4_Functions_and_Generators.C21_Benchmarking_and_Function_Pitfalls.timer2 as timer2

from math import sqrt

reps = 10_000
repslist = list(range(reps))


def mathMod():
    for i in repslist:
        res = sqrt(i)
    return res


def powCall():
    for i in repslist:
        res = pow(i, .5)
    return res


def powExpr():
    for i in repslist:
        res = i ** .5
    return res


print(sys.version)
for test in (mathMod, powCall, powExpr):
    elapsed, result = timer2.bestoftotal(test, _reps1=5, _reps=1000)
    print(f'{test.__name__}: {elapsed:.5f} => {result}')
