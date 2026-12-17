#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29


def isPrime(number):
    if not isinstance(number, (int, float)) or number <= 1:
        print('Invalid input:', number)
        return

    x = number // 2  # 对于某个大于 1 的 num，从其一半开始测试
    while x > 1:
        if number % x == 0:  # 余数为 0？说明找到了因子
            print(number, 'has factor', x)
            break  # 立即退出循环，并跳过 else 分支
        x -= 1
    else:  # 当 x 递减至 1 正常退出循环时执行
        print(number, 'is prime')


if __name__ == '__main__':
    tests = (27, 24, 13, 13.0, 15, 15.0, 3, 2, 1, -3)
    for test in tests:
        isPrime(test)
