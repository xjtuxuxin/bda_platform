#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertDiscreteCut.py
# @Author: linasun
# @Date  : 2019/7/16
# @Desc  : 对数据进行离散化
# @Desc  :1)自定义区间离散；2）等宽法分箱离散；3)等频法分箱离散
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
import pandas as pd
from Utils.FrameworkLogger import logger

class DataDiscreteCutRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameter = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        output_map = {}

        for column in self.__parameter:
            attribute = column["name"]
            way = column["method"]
            para = column["para"]

            if way == DISCRETE_METHOD_BY_EQUAL_WIDTH:
                # 等宽法分箱离散
                cut = pd.cut(self.__data_frame[attribute], bins=int(para), labels=range(int(para)))
            elif way == DISCRETE_METHOD_BY_SELF_DEFINE_INTERVAL:
                # 自定义区间离散
                cut = pd.cut(self.__data_frame[attribute], bins=eval(para),labels=range(para.count(",")))
            else:
                # 等频法分箱离散
                k = int(para)
                # w1 = [1.0 * i / k for i in range(k + 1)]
                # w = self.__data_frame[attribute].describe(percentiles=w1)[4:4 + k + 1]
                try:
                    cut = pd.qcut(self.__data_frame[attribute], k, labels=range(k), duplicates='raise')
                except Exception as e:
                    logger.error(e)
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_02"
                    return output_map

            self.__data_frame[attribute + "_isDiscrete"] = cut.to_frame()

        # 定义返回结果:o1定义原始的数据输出，o2定义过滤后的结果输出

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
