#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertDataSplit.py
# @Author: huan_liu
# @Date  : 2019/7/5
# @Desc  : 数据划分——训练集/测试集

from sklearn.model_selection import train_test_split
from dataprocentity.DataFrameEntity import *
from dataprocentity.ArrayEntity import *
from common.ConstVariables import *


# 数据划分
class DataConvertDataSplitRequest:

    def __init__(self, parameter, enitity):
        self.enitity = enitity
        if hasattr(self.enitity, 'data_frame')==True:
            self.__data_frame = enitity.data_frame
        else:
            self.__array =  enitity.array
        self.__test_size = float(parameter["test_size"])
        self.__random_state = int(parameter["random_state"])
        self.__other_param = enitity.other_param

    def algorithm_process(self):
        # 数据划分
        output_map = {}
        try:
            if hasattr(self.enitity, 'data_frame')==True:
                train_xy, test_xy = train_test_split(self.enitity.data_frame, test_size=self.__test_size,
                                                 random_state=self.__random_state)

            # o1分割后的训练集
                output_port_01 = DataFrameEntity(train_xy, train_xy.shape, train_xy.columns,
                                             self.__other_param)
                output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
            # o2分割后的测试集
                output_port_02 = DataFrameEntity(test_xy, test_xy.shape, test_xy.columns,
                                             self.__other_param)
                output_map[OUTPUT_PORT_PREFIX + "02"] = output_port_02
            else:
                train = []
                test = []
                train_size = int(len(self.__array[0]) * (1-self.__test_size))
                test_size = len(self.__array[0]) - train_size
                train_X = self.__array[0][:train_size]
                train_Y = self.__array[1][:train_size]
                test_X = self.__array[0][:test_size]
                test_Y = self.__array[1][:test_size]
                train.append(train_X)
                train.append(train_Y)
                test.append(test_X)
                test.append(test_Y)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_09"
            return output_map
            # 定义返回结果:o1定义原始的数据输出

            # o1分割后的训练集
            output_port_01 = ArrayEntity(train,self.__other_param)
            output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
            # o2分割后的测试集
            output_port_02 = ArrayEntity(test,self.__other_param)
            output_map[OUTPUT_PORT_PREFIX + "02"] = output_port_02
        return output_map
