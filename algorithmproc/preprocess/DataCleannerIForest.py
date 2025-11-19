#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataCleannerIForest.py
# @Author: lixing
# @Date  : 2019/7/10
# @Desc  :
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from sklearn.ensemble import IsolationForest
from Utils.FrameworkLogger import logger
import numpy as np
import pandas as pd
from Utils.ValidateUtils import *


class DataCleanerIForestRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.max_samples = parameter["max_samples"]
        self.max_features = str(parameter["max_features"])
        self.bootstrap = parameter["bootstrap"]
        self.contamination = float(parameter["contamination"])
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        data_frames = self.__data_frame.select_dtypes(exclude=object)
        data_frame_copy = self.__data_frame.copy()

        output_map = {}

        if int(self.max_features) > data_frames.shape[1]:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_02"
            return output_map

        if is_number(self.max_samples):
            if is_integer(self.max_samples):
                self.max_samples = int(self.max_samples)
            else:
                self.max_samples = float(self.max_samples)
        if is_number(self.max_features):
            if is_integer(self.max_features):
                self.max_features = int(self.max_features)
            else:
                self.max_features = float(self.max_features)
        try:
            model = IsolationForest(max_samples=self.max_samples, contamination=self.contamination, bootstrap=self.bootstrap, max_features=self.max_features)
            model.fit(data_frames.fillna(0))
            data_frame_copy['label'] = model.predict(data_frames.fillna(0))
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_03"
            return output_map
        # 定义返回结果
        # 第一个端口输出正常值（no label），第二个端口输出异常值（no label），第三个端口输出全部数据with label
        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        output_port_03 = DataFrameEntity(data_frame_copy, data_frame_copy.shape, data_frame_copy.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "03"] = output_port_03

        formal_data_frame = data_frame_copy.loc[data_frame_copy['label'] == 1].drop('label', axis=1)
        informal_data_frame = data_frame_copy.loc[data_frame_copy['label'] == -1].drop('label', axis=1)

        output_port_01 = DataFrameEntity(formal_data_frame, formal_data_frame.shape, formal_data_frame.columns, self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01

        output_port_02 = DataFrameEntity(informal_data_frame, informal_data_frame.shape, informal_data_frame.columns, self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "02"] = output_port_02

        return output_map
