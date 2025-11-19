#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ConfigInstance.py
# @Author: xin_xu
# @Date  : 2019/9/20
# @Desc  : 系统的全局配置信息


# 保留配置单例
class ConfigInstance:
    _instance = None  # 创建一个类变量

    def __new__(cls, *args, **kwargs):  # 定义一个new方法
        if not cls._instance:  # 保证object.__new__(cls)方法只会调用一次
            cls._instance = object.__new__(cls)  # 创建实例方法
        return cls._instance

    def __init__(self, *args):
        if len(args) == 1:
            print("config ok!")

