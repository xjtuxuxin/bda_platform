#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryChiSquareTest.py
# @Author: lixing
# @Date  : 2019/7/8
# @Desc  : 卡方检验


from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
from algorithmlibs.discoverylib.ChiSquareTest import *
import json
from Utils.NpEncoder import *

# 卡方检验


class DataDiscoveryChiSquareTest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        try:
            chi_json = []
            feature = ""
            label = ""
            alpha = 0
            attribute = []
            for column in self.__parameters:
                attribute.append(column["name"])
                if column["method"] == "feature":
                    feature = column["name"]
                    alpha = float(column["alpha"])
                else:
                    label = column["name"]
            chi_test = ChiSquareTest(self.__data_frame.dropna(subset=attribute))
            chi_result = chi_test.process(feature, label, alpha)
            chi_obj = dict()
            chi_obj["p"] = chi_result[0]
            chi_obj["explain"] = chi_result[1]
            chi_json.append(chi_obj)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_01"
            return output_map

        output_port_01 = DisplayEntity(json.dumps(chi_json, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
