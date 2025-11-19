#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataCleanerDeleteMissingValueRequest.py
# @Author: lixing
# @Date  : 2019/7/6
# @Desc  :
import pandas as pd
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from Utils.ValidateUtils import *


class DataCleanerDeleteMissingValueRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        output_map = {}
        try:
            new_data_frame = self.__data_frame.dropna()
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_05"
            return output_map

        output_port_01 = DataFrameEntity(new_data_frame, new_data_frame.shape,
                                         new_data_frame.columns, self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
