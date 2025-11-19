#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : RedisUtilsTestCase.py
# @Author: xin_xu
# @Date  : 2019/7/9
# @Desc  : 读写redis的工具类测试
from sharedinstance.RedisInstance import *

RedisInstance("202.117.13.228", 6379)

util = RedisInstance()
# dic={"a1":"aa","b1":"bb"}
# util.hmset("dic_name1",dic)
tt = util.hgetall("dic_name1")
print(tt["fefea"])