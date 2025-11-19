#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : AttributeGenerated.py
# @Author: lixing
# @Date  : 2020/7/6
# @Desc  : 属性生成

import featuretools.variable_types as vtypes
import featuretools as ft
from algorithmlibs.preprocesslib.DataFrameValueDetection import *
from sklearn.preprocessing import LabelEncoder
import math
import re
# 自动特征工程算子
class AttributeGeneratedRequest:

    def __init__(self, parameter, data_frame_enitity):

        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        for column in self.__parameters:
            attribute = column["name"]
            expression = column["expression"]
            self.__data_frame.eval(expression, inplace=True)
            # 定义返回结果
        output_map = {}

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)

        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map

