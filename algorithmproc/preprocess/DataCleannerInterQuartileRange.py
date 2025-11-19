#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataCleannerInterQuartileRange.py
# @Author: lixing
# @Date  : 2019/7/10
# @Desc  :
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
import pandas as pd


class DataCleanerInterQuartileRangeRequest:

    def __init__(self, parameter,data_frame_enitity):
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
                quarter = d.quantile(.25)
                three_quarters = d.quantile(.75)
                inter_quartile_range = three_quarters - quarter
                outlier_step = 1.5 * inter_quartile_range
                self.__data_frame[attribute+'_isAnomaly'] = (d < quarter - outlier_step) | (d > three_quarters + outlier_step)
                self.__data_frame[attribute + '_isAnomaly'] = self.__data_frame[attribute+'_isAnomaly'].astype(object)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_07"
            return output_map

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns, self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
