#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Created by 天道酬勤 on 2026/11/29


def copyDict(d):
    """
    Copy a dictionary and return the copy.
    """
    new = {}
    for k in d:
        new[k] = d[k]
    return new


def addDict(d1, d2):
    """
    Add two dictionaries together and return the result.
    """
    new = copyDict(d1)
    for k in d2:
        new[k] = d2[k]
    return new
