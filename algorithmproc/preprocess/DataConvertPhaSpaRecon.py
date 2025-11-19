#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertPhaSpaRecon.py
# @Author: linasun
# @Date  : 2020/6/23
# @Desc  :相空间重构，用于非线性时间序列模型
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *
from dataprocentity.ArrayEntity import ArrayEntity
from algorithmlibs.modellib.autoregression.PhaSpaRecon import *
from algorithmlibs.modellib.autoregression.PhaSpa2VoltCoef import *

class DataConvertPhaSpaReconRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__tau = int(parameter["tau"])
        self.__m = int(parameter["m"])
        self.__p = int(parameter["p"])
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        data = np.transpose(self.__data_frame.values)[0]
        data = (data - np.mean(data)) / (np.max(data) - np.min(data))
        [xn_train, dn_train] = PhaSpaRecon(data, self.__tau, self.__m).fit()
        [h, Un] = PhaSpa2VoltCoef(xn_train, self.__p).fit()

        sliding_array = []
        sliding_array.append(np.array(np.transpose(Un)))
        sliding_array.append(np.array(dn_train))

        # 定义返回结果
        output_map = {}

        output_port_01 = ArrayEntity(sliding_array,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
