#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : EvaluationEntity
# @Author: yuegd 
# @Date  : 2019/7/24 
# @Desc  : 此类用来描述评估结果输出，所有返回json结构的评估算子可以用此类来承载


class EvaluationEntity:

    def __init__(self, json):
        self.__json = json

    @property
    def json(self):
        return self.__json
