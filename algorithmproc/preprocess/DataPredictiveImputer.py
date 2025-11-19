#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataPredictiveImputer.py
# @Author: lixing
# @Date  : 2019/7/6
# @Desc  :
from predictive_imputer import predictive_imputer
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *


class DataPredictiveImputerRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        attributes = []
        methods = ""
        # 定义返回结果
        output_map = {}
        try:
            for column in self.__parameters:
                attribute = column["name"]
                method = column["method"]
                attributes.append(attribute)
                methods = method
            impute = predictive_imputer.PredictiveImputer(f_model=methods)
            self.__data_frame[attributes] = impute.fit(self.__data_frame[attributes]).transform(self.__data_frame[attributes])
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_10"
            return output_map

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns, self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
