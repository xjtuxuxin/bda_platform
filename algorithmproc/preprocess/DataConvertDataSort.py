#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertDataSort.py
# @Author: lixing
# @Date  : 2019/7/11
# @Desc  :数据排序
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity


# 读取Excel文件
class DataConvertDataSortRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        new_data_frame = self.__data_frame.copy()
        asc = True
        attributes = []
        methods = []
        # 定义返回结果
        output_map = {}
        for column in self.__parameters:
            attribute = column["name"]
            attributes.append(attribute)
            method = column["method"]
            methods.append(DATA_FRAME_SORTING_TYPE[method])
        try:
            self.__data_frame = self.__data_frame.sort_values(by=attributes, axis=0, ascending=methods)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_09"
            return output_map

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map