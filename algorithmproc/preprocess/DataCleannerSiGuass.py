#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataCleannerSiGuass.py
# @Author: lixing
# @Date  : 2019/7/10
# @Desc  :SiGuass离群点检测
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *


class DataCleanerSiGaussRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        try:
            for column in self.__parameters:
                attribute = column["name"]
                d = self.__data_frame[attribute]
                mean = self.__data_frame[attribute].mean()
                std = 3 * self.__data_frame[attribute].std()
                lowerRange = mean - std
                upperRange = mean + std
                self.__data_frame[attribute + '_isAnomaly'] = (d < lowerRange) | (
                            d > upperRange)
                self.__data_frame[attribute + '_isAnomaly'] = self.__data_frame[attribute + '_isAnomaly'].astype(object)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_09"
            return output_map

        # 输出True为离群值，False为正常值
        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
