#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29
import math

from timeit import repeat
from functools import reduce
from operator import mul


def fact_rec(N):
    """Recursive factorial function"""
    if N == 0:
        return 1
    else:
        return N * fact_rec(N - 1)


def fact_reduce(N):
    """Factorial function using reduce"""
    return reduce(lambda x, y: x * y, range(1, N + 1), 1)


def fact_reduce_mul(N):
    """Factorial function using reduce and operator.mul"""
    return reduce(mul, range(1, N + 1), 1)


def fact_loop(N):
    """Iterative factorial function"""
    result = 1
    for i in range(2, N + 1):
        result *= i
    return result


def fact_math(N):
    """Factorial function using math.factorial"""
    return math.factorial(N)


if __name__ == '__main__':
    print(fact_rec(6), fact_reduce(6), fact_reduce_mul(6), fact_loop(6), fact_math(6))  # 6*5*4*3*2*1: all 720
    print(fact_rec(500) == fact_reduce(500) == fact_reduce_mul(500) == fact_loop(500) == fact_math(500))  # True

    for test in (fact_rec, fact_reduce, fact_reduce_mul, fact_loop, fact_math):
        print(test.__name__, min(repeat(lambda: test(500), repeat=5, number=1000)))
