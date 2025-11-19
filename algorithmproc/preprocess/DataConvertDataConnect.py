#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertDataConnect.py
# @Author: lixing
# @Date  : 2019/7/11
# @Desc  :数据连接
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
import pandas as pd


class DataConvertDataConnectRequest:

    def __init__(self, parameter, data_frame_enitity1,data_frame_enitity2):
        self.__data_frame1 = data_frame_enitity1.data_frame
        self.__data_frame2 = data_frame_enitity1.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        left_arr = []
        right_arr = []
        # 定义返回结果
        output_map = {}
        try:
            for column in self.__parameters:
                left_on = column["left_on"]
                right_on = column["right_on"]
                left_arr.append(left_on)
                right_arr.append(right_on)
                how = column["how"]
            new_data_frame = pd.merge(self.__data_frame1, self.__data_frame2, how=how, left_on=left_arr, right_on=right_arr)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_06"
            return output_map

        output_port_01 = DataFrameEntity(new_data_frame, new_data_frame.shape, new_data_frame.columns)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map