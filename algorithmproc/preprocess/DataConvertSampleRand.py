#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertSampleRand.py
# @Author: linasun
# @Date  : 2019/7/15
# @Desc  : 对数据进行随机抽样
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity


class DataSampleRandRequest:

    def __init__(self,parameter ,data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__n = parameter["nRow"]
        self.__fraction = parameter["Frac"]
        self.__replace = parameter["Replace"]
        self.__seed = parameter["Seed"]
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果:o1定义原始的数据输出，o2定义过滤后的结果输出
        output_map = {}
        try:
            if self.__seed == 'None':
                self.__seed = None
            if self.__n == "NONE":
                rand_sample = self.__data_frame.sample(frac=float(self.__fraction), replace=DATA_FRAME_SAMPLE_REPLACE[self.__replace], weights=None,
                                                   random_state=self.__seed, axis=None)
            else:
                rand_sample = self.__data_frame.sample(n=int(self.__n), replace=DATA_FRAME_SAMPLE_REPLACE[self.__replace], weights=None,
                                                   random_state=self.__seed, axis=None)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_13"
            return output_map

        output_port_01 = DataFrameEntity(rand_sample, rand_sample.shape, rand_sample.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
