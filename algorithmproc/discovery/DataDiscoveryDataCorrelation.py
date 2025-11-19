#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryDataCorrelation.py
# @Author: lixing
# @Date  : 2019/7/8
# @Desc  : 数据列相关系数矩阵

from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
import numpy as np
import json
from Utils.NpEncoder import *


# 相关系数
class DataDiscoveryDataCorrelation:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        try:
            attributes = []
            for column in self.__parameters:
                attribute = column["name"]
                attributes.append(attribute)
            corr = self.__data_frame[attributes].corr()
            corr_json = []
            correlation = []
            for i in range(corr.shape[0]):
                for j in range(corr.shape[1]):
                    json_array = []
                    json_array.append(i)
                    json_array.append(j)
                    json_array.append(round(corr.values[i][j], 4))
                    corr_json.append(json_array)

            corr_obj = dict()
            corr_obj["column"] = attributes
            corr_obj["row"] = attributes
            corr_obj["data"] = corr_json
            correlation.append(corr_obj)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_02"
            return output_map

        output_port_01 = DisplayEntity(json.dumps(correlation, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
