#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataCleannerDropDuplicate.py
# @Author: lixing
# @Date  : 2019/7/6
# @Desc  :去重算子
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *


class DataCleanerDropDuplicatesRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        attributes = []
        methods = ""
        output_map = {}
        try:
            for column in self.__parameters:
                attribute = column["name"]
                method = column["method"]
                attributes.append(attribute)
                methods = method
            self.__data_frame = self.__data_frame.drop_duplicates(subset=attributes, keep=methods)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_06"
            return output_map
        # 定义返回结果

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
