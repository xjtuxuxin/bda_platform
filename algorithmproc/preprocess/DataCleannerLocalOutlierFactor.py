#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataCleannerLocalOutlierFactor.py
# @Author: lixing
# @Date  : 2019/7/9
# @Desc  :LOF离群点检测算法

from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from sklearn.neighbors import LocalOutlierFactor
import numpy as np
import pandas as pd


def localoutlierfactor(data, predict,n_neighbors,contamination,algorithm):
    clf = LocalOutlierFactor(n_neighbors, algorithm=algorithm, contamination=contamination, n_jobs=-1)
    clf.fit(data)
    # 记录 k 邻域距离
    predict['k distances'] = clf.kneighbors(predict)[0].max(axis=1)
    # 记录 LOF 离群因子，做相反数处理
    predict['local outlier factor'] = -clf._decision_function(predict.iloc[:, :-1])
    return predict


def lof(data, predict, n_neighbors,contamination,algorithm):
        # 判断是否传入测试数据，若没有传入则测试数据赋值为训练数据
        try:
            if predict == None:
                predict = data.copy()
        except Exception:
            pass
        predict = pd.DataFrame(predict)
        # 计算 LOF 离群因子
        predict = localoutlierfactor(data, predict,n_neighbors,contamination,algorithm)
        # 根据阈值划分离群点与正常点
        # outliers = predict[predict['local outlier factor'] > method].sort_values(by='local outlier factor')
        # inliers = predict[predict['local outlier factor'] <= method].sort_values(by='local outlier factor')
        # print(outliers)
        # print(inliers)
        # return outliers, inliers
        return predict


class DataCleanerLocalOutlierFactorRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self._n_neighbors = int(parameter["n_neighbors"])
        self._threshold = float(parameter["threshold"])
        self._algorithm = parameter["algorithm"]
        self.contamination = float(parameter["contamination"])
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
            output_map = {}

            data_frame = self.__data_frame
            data_frames = self.__data_frame.select_dtypes(exclude=object)
            if self._n_neighbors > data_frames.shape[0]:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_01"
                return output_map

            try:
                predict = lof(data=data_frames.fillna(0),predict=data_frames.fillna(0), n_neighbors=self._n_neighbors,
                              contamination=self.contamination,algorithm=self._algorithm)
                data_frame["LOF_VALUE"] = pd.DataFrame(predict)["local outlier factor"]
                outlier_data_frame = data_frame[data_frame['LOF_VALUE'] >= self._threshold].sort_values(
                    by='LOF_VALUE').drop('LOF_VALUE', axis=1)
                normal_data_frame = data_frame[data_frame['LOF_VALUE'] < self._threshold].sort_values(
                    by='LOF_VALUE').drop('LOF_VALUE', axis=1)
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_00_11"
                return output_map

            output_map[ALGORITHM_EXECUTE_RESULT] = 1

            output_port_01 = DataFrameEntity(outlier_data_frame, outlier_data_frame.shape,
                                             outlier_data_frame.columns, self.__other_param)
            output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01

            output_port_02 = DataFrameEntity(normal_data_frame, normal_data_frame.shape, normal_data_frame.columns,self.__other_param)
            output_map[OUTPUT_PORT_PREFIX + "02"] = output_port_02
            return output_map
