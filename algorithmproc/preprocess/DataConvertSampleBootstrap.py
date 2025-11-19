#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertSampleBootstrap.py
# @Author: linasun
# @Date  : 2019/7/15
# @Desc  : 对数据进行随机抽样:BootStrap
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
from astropy.stats import bootstrap
import pandas as pd


class DataSampleBootstrapRequest:

    def __init__(self, parameter,data_frame_enitity ):
        self.__data_frame = data_frame_enitity.data_frame
        self.__boot_num = parameter["BootNum"]
        self.__sample = int(parameter["Sample"])
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        try:
            data_frames_copy = self.__data_frame.select_dtypes(exclude=object)  # 选择数值列
            data_frames_copy = data_frames_copy.fillna(0)  # 消除NAN
            data_frames_copy["INDEX"] = data_frames_copy.index #z增加一列行号
            boot_result = bootstrap(data_frames_copy.values, self.__boot_num, self.__sample)
            boot_sample = self.__data_frame.ix[boot_result[0][:,-1],:]
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_11"
            return output_map

        output_port_01 = DataFrameEntity(boot_sample, boot_sample.shape, boot_sample.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
