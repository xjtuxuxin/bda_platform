#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertTimeSliding.py
# @Author: lixing
# @Date  : 2019/7/13
# @Desc  :时间滑窗
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *
from dataprocentity.ArrayEntity import ArrayEntity

class DataConvertTimeSlidingRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self._look_back = int(parameter["look_back"])
        self._look_forward = int(parameter["look_forward"])
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        sliding_array = []
        dataX = []
        dataY = []
        data_array = self.__data_frame.values
        # 定义返回结果
        output_map = {}
        try:
            for i in range(len(data_array) - self._look_back - self._look_forward+1):
                a = data_array[i:(i + self._look_back)]
                dataX.append(a)
                b = data_array[i + self._look_back:(i + self._look_back + self._look_forward)]
                dataY.append(b)

            sliding_array.append(np.array(dataX))
            sliding_array.append(np.array(dataY))
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_15"
            return output_map

        output_port_01 = ArrayEntity(sliding_array,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
