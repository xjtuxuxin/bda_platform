#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryTTest.py
# @Author: li_xing
# @Date  : 2019/7/8
# @Desc  : T检验


from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
from algorithmlibs.discoverylib.TTest import *
import json
from Utils.NpEncoder import *


# T检验


class DataDiscoveryTTest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        try:
            t_json = []
            kind = int(self.__parameters["kind"])
            name = self.__parameters["name"]
            mean = float(self.__parameters["mean"])
            alpha = float(self.__parameters["alpha"])
            if kind == 1:
                t_test_1 = TTest(self.__data_frame[name].dropna().values, kind=1)
                t_result_1 = t_test_1.process(mean=mean, alpha=alpha)
                t_obj_1 = dict()
                t_obj_1["p"] = t_result_1[0]
                t_obj_1["explain"] = t_result_1[1]
                t_json.append(t_obj_1)
            else :
                t_test_2 = TTest(data_frame=self.__data_frame, kind=2)
                t_result_2 = t_test_2.process(col1=name[0], col2=name[1],mean=mean,alpha=alpha)
                t_obj_2 = dict()
                t_obj_2["p"] = t_result_2[0]
                t_obj_2["explain"] = t_result_2[1]
                t_json.append(t_obj_2)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_08"
            return output_map

        output_port_01 = DisplayEntity(json.dumps(t_json, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
