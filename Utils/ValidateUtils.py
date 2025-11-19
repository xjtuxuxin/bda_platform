#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ValidateUtils.py
# @Author: xin_xu
# @Date  : 2019/9/18
# @Desc  : 参数校验工具类
import re


def is_ip(ip):
    p = re.compile('^((?:(?:25[0-5]|2[0-4]\\d|[01]?\\d?\\d)\\.){3}(?:25[0-5]|2[0-4]\\d|[01]?\\d?\\d))')
    if p.match(ip):
        return True
    else:
        return False


# 是否为空字符串
def is_empty_string(strs):
    if strs is None or strs == "":
        return True
    else:
        return False


# 数字
def is_number(num):
    pwd_pattern = re.compile(r'^(\-|\+)?\d+(\.\d+)?$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 整数
def is_integer(num):
    pwd_pattern = re.compile(r'^-?[1-9]\d*$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 非零正整数
def is_positive_integer(num):
    pwd_pattern = re.compile(r'^[1-9]\d*$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 非零负整数
def is_negative_integer(num):
    pwd_pattern = re.compile(r'^-[1-9]\d*$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 非正整数
def is_none_positive_integer(num):
    pwd_pattern = re.compile(r'^((-\d+)|(0+))$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 非负整数
def is_none_negative_integer(num):
    pwd_pattern = re.compile(r'^\d+$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 浮点数
def is_float(num):
    pwd_pattern = re.compile(r'^(-?\d+)(\.\d+)?$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 正浮点数
def is_positive_float(num):
    pwd_pattern = re.compile(r'^[1-9]\d*\.\d*|0\.\d*[1-9]\d*$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 负浮点数
def is_negative_float(num):
    pwd_pattern = re.compile(r'^-([1-9]\d*\.\d*|0\.\d*[1-9]\d*)$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 非正浮点数
def is_none_positive_float(num):
    pwd_pattern = re.compile(r'^((-\d+(\.\d+)?)|(0+(\.0+)?))$')
    if pwd_pattern.match(num):
        return True
    else:
        return False


# 非负浮点数
def none_negative_float(num):
    pwd_pattern = re.compile(r'^\d+(\.\d+)?$')
    if pwd_pattern.match(num):
        return True
    else:
        return False
