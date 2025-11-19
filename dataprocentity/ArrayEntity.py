#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : EvaluationEntity
# @Author: yuegd 
# @Date  : 2019/7/24 
# @Desc  : 此类用来描述评估结果输出，所有返回json结构的评估算子可以用此类来承载
from dataprocentity.ParameterEntity import *


class ArrayEntity:

    def __init__(self, array, other_param=ParameterEntity()):
        self.__array = array
        self.__other_param = other_param

    @property
    def array(self):
        return self.__array

    @property
    def other_param(self):
        return self.__other_param