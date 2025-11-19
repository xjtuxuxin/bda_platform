#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertDataMerge.py
# @Author: lixing
# @Date  : 2019/7/11
# @Desc  :数据合并
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
import pandas as pd


class DataConvertDataMergeRequest:

    def __init__(self, parameter, data_frame_enitity1,data_frame_enitity2):
        self.__data_frame1 = data_frame_enitity1.data_frame
        self.__data_frame2 = data_frame_enitity2.data_frame
        self._join = parameter["join"]
        self.__concat= parameter["concat"]
        self.__other_param = data_frame_enitity1.other_param

    def algorithm_process(self):
        # 定义返回结果:o1定义原始的数据输出，o2定义过滤后的结果输出
        output_map = {}
        try:
            new_data_frame = pd.concat([self.__data_frame1, self.__data_frame2], join=self._join,axis=DATA_MERGE_AXIS[self.__concat], verify_integrity=True,ignore_index=True)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_08"
            return output_map

        output_port_01 = DataFrameEntity(new_data_frame, new_data_frame.shape, new_data_frame.columns, self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
