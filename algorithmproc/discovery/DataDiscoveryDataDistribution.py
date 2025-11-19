#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryDataDistribution.py
# @Author: lixing
# @Date  : 2019/7/8
# @Desc  : 数据分布

from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
import numpy as np
import json
from Utils.NpEncoder import *

# 数据分布
class DataDiscoveryDataDistribution:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        try:
            distribution_json = []
            name_array = []
            all_json = []
            for column in self.__parameters:
                array = []
                attribute = column["name"]
                value = np.histogram(self.__data_frame[attribute].dropna().values, bins=10)
                name_array.append(attribute)

                for i in range(10):
                    each_array=[]
                    each_array.append(value[1][i])
                    each_array.append(value[1][i+1])
                    each_array.append(value[0][i])
                    array.append(each_array)
                distribution_json.append(array)
            all_json.append(distribution_json)
            all_json.append(name_array)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_03"
            return output_map

        output_port_01 = DisplayEntity(json.dumps(all_json, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
