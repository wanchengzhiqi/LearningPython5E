#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/27
import timeit


# 2A. 词法作用域铁律：外部定义的函数绝不会去读取调用者 (inner) 的局部变量
def read_secret():
    return secret_value  # 编译期锁定在当前模块 (__main__) 全局查找


try:
    timeit.timeit(stmt=read_secret, setup="secret_value = 42", number=1)
except NameError as exc:
    print("2A. 词法作用域验证（callable 不读 setup 局部变量）:", type(exc).__name__, "->", exc)


# 2B. callable setup 的局部变量在 setup() 返回后即销毁，stmt 看不到
def prepare_config():
    cfg_timeout = 30  # 仅存活于 prepare_config 栈帧内


try:
    timeit.timeit(stmt="cfg_timeout + 1", setup=prepare_config, number=1)
except NameError as exc:
    print("2B. callable setup 局部隔离验证:", type(exc).__name__, "->", exc)

# 2C. globals 名字被重绑定时的静态局部判定陷阱
try:
    # 编译器在 inner 中看到 count += 1，将其静态判定为局部变量 (L)
    timeit.timeit(stmt="count += 1", globals={"count": 0}, number=1)
except UnboundLocalError as exc:
    print("2C. globals 变量重绑定触发静态局部判定:", type(exc).__name__, "->", exc)

# 对比：原地修改可变字典元素并非重绑定名字 stats，因此正常走 G 查找并修改外部对象
stats = {"processed": 0}
timeit.timeit(stmt="stats['processed'] += 1", globals={"stats": stats}, number=5)
assert stats["processed"] == 5
print("2C 对比（原地修改可变对象会穿透回外部）:", stats)
