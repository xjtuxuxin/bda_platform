#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryFTest.py
# @Author: li_xing
# @Date  : 2019/7/8
# @Desc  : F检验


from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
from algorithmlibs.discoverylib.FTest import *
import json
from Utils.NpEncoder import *

# F检验


class DataDiscoveryFTest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        try:
            f_json = []
            side = int(self.__parameters["side"])
            name = self.__parameters["name"]
            alpha = float(self.__parameters["alpha"])
            f_test = FTest(data_frame=self.__data_frame, side=side)
            f_result = f_test.process(col_1=name[0], col_2=name[1], alpha=alpha)
            t_obj = dict()
            t_obj["p"] = f_result[0]
            t_obj["explain"] = f_result[1]
            f_json.append(t_obj)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_06"
            return output_map


        output_port_01 = DisplayEntity(json.dumps(f_json, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
