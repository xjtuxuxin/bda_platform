#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertStandardScale.py
# @Author: linasun
# @Date  : 2019/7/17
# @Desc  : 对数据进行列标准化：1) Z-Score; 2) Min-Max; 3) Decimal_Scaling

from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler
import pandas as pd
import numpy as np


class DataStandardScaleRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameter = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果:o1定义原始的数据输出，o2定义过滤后的结果输出
        output_map = {}
        data_frame = self.__data_frame.select_dtypes(exclude=object)
        try:
            for column in self.__parameter:
                attribute = column["name"]
                way = column["method"]
                data_column = data_frame[attribute]

                if way == STANDANDIZATION_METHOD_BY_Z_SCORE:
                    # z-score 标准法
                    scaler = StandardScaler()
                    standard = scaler.fit_transform(data_column.to_frame())
                elif way == STANDANDIZATION_METHOD_BY_MIN_MAX:
                    # min_max 方法
                    min_max_scaler = MinMaxScaler()
                    standard = min_max_scaler.fit_transform(data_column.to_frame())
                elif way == STANDANDIZATION_METHOD_BY_DECIMAL:
                    temp = np.ceil(np.log10(data_column.abs().max()))
                    standard = data_column / (10 * temp)

                self.__data_frame[attribute + "_isScale"] = pd.DataFrame(standard)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_14"
            return output_map

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
