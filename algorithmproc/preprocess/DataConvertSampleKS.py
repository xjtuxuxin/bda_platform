#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertSampleKS.py
# @Author: linasun
# @Date  : 2019/7/16
# @Desc  : 对数据进行随机抽样:kennardstonealgorithm
# @Desc  : 该方法只适合于纯数值类型的数据
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
import pandas as pd
import numpy as np
from algorithmlibs.preprocesslib.PreprocessLib import kennardstonealgorithm


class DataSampleKSRequest:

    def __init__(self, parameter,data_frame_enitity ):
        self.__data_frame = data_frame_enitity.data_frame
        self.__sample = parameter["Sample"]
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        data_frames = self.__data_frame.select_dtypes(exclude=object)

        data_frames = data_frames.fillna(0)  # 消除NAN
        selected_sample_numbers, remaining_sample_numbers = kennardstonealgorithm(
            data_frames.values, self.__sample)
        try:
            ks_sample = self.__data_frame.ix[selected_sample_numbers,:]
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_12"
            return output_map

        output_port_01 = DataFrameEntity(ks_sample, ks_sample.shape, ks_sample.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
