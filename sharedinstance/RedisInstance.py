#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : RedisUtils.py
# @Author: xin_xu
# @Date  : 2019/7/9
# @Desc  : 读写redis的类，单例，在系统初始化时候就创建完成
import redis
from common.ConstVariables import REDIS_DB_INDEX_FOR_PIPELINE_EXECUTION_RESULT


class RedisInstance:
    _instance = None  # 创建一个类变量

    def __new__(cls, *args, **kwargs):  # 定义一个new方法
        if not cls._instance:  # 保证object.__new__(cls)方法只会调用一次
            cls._instance = object.__new__(cls)  # 创建实例方法
        return cls._instance

    def __init__(self, *args):
        if len(args) == 3:
            self.__redis = redis.Redis(host=args[0], port=args[1], password=args[2], db=REDIS_DB_INDEX_FOR_PIPELINE_EXECUTION_RESULT, decode_responses=True)

    def set(self, key, value):
        return self.__redis.set(key, value)

    def get(self, key):
        return self.__redis.get(key)

    def hset(self, name, key, value):
        return self.__redis.hset(name, key, value)

    def hget(self, name, key):
        return self.__redis.hget(name, key)

    def hgetall(self, name):
        return self.__redis.hgetall(name)

    def hmset(self, name, dic):
        return self.__redis.hmset(name,dic)

    def remove(self, key):
        return self.__redis.delete(key)


