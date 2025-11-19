#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataCleanerDataImputer.py
# @Author: lixing
# @Date  : 2019/7/6
# @Desc  :
import pandas as pd
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from Utils.ValidateUtils import *


class DataCleanerDataImputerRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        output_map = {}
        for column in self.__parameters:
            column_name = column["name"]
            method = column["method"]
            value = column["value"]
            impute_method = column["imputermethod"]
            try:
                if is_number(value):
                    if is_integer(value):
                        value = int(value)
                    else:
                        value = float(value)
                if method == CONSTANT_VALUE_IMPUTER :
                    self.__data_frame[column_name] = self.__data_frame[column_name].fillna(value)
                if method == STATISTIC_VALUE_IMPUTER :
                    if impute_method == STATISTIC_VALUE_IMPUTER_MEAN :
                        self.__data_frame[column_name] = self.__data_frame[column_name].fillna(self.__data_frame[column_name].mean())

                    elif impute_method == STATISTIC_VALUE_IMPUTER_MEDIAN:
                        self.__data_frame[column_name] = self.__data_frame[column_name].fillna(
                            self.__data_frame[column_name].median())

                    elif impute_method == STATISTIC_VALUE_IMPUTER_MEDIAN_MOST_FREQUENT:
                        self.__data_frame[column_name] = self.__data_frame[column_name].fillna(
                            self.__data_frame[column_name].mode().iloc[0])

                if method == INTERPOLATION_IMPUTER:
                    self.__data_frame[column_name] = self.__data_frame[column_name].interpolate(method=impute_method)
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_04"
                return output_map
        # 定义返回结果

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
