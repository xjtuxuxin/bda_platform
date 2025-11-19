#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BasicStatistic.py
# @Author: linasun
# @Date  : 2019/7/8
# @Desc  : 基本统计量，包括：数据个数、均值、标准差、次序统计量

import pandas as pd
import numpy as np
from scipy import stats


class BasicStatisticsLib:

    def __init__(self, data_frame):
        self.__data_frame = data_frame

    # 提取出数值型数据
    def numeric_data(self):
        num_column = self.__data_frame.mean().index
        data_object = self.__data_frame[num_column]
        return data_object

    # 按列统计数据个数
    def data_count(self):
        dcount = self.__data_frame.count()
        return dcount

    # 按列计算均值mean
    def data_mean(self):
        dmean = self.__data_frame.mean()
        return dmean

    # 按列计算标准差std
    def data_std(self):
        dstd = self.__data_frame.std()
        return dstd

    # 按列计算中位数median
    def data_median(self):
        dmedian = self.__data_frame.median()
        return dmedian

    # 按列计算最小值min
    def data_min(self):
        num_column = self.__data_frame.mean().index
        data_object = self.__data_frame[num_column]
        dmin = data_object.min()
        return dmin

    # 按列计算最大值max
    def data_max(self):
        num_column = self.__data_frame.mean().index
        data_object = self.__data_frame[num_column]
        dmax = data_object.max()
        return dmax

    # 计算次序统计量（分位数）
    def data_quant(self, pars):
        dquant = self.__data_frame.quantile(pars)
        return dquant

    # 计算数据的范数
    def data_norm(self):
        column_num = self.__data_frame.mean().index
        data_object = self.__data_frame[column_num]
        new_data1 = np.zeros(data_object.shape[1])  # 随机创建一个ndarray对象;
        new_data2 = np.zeros(data_object.shape[1])
        new_data3 = np.zeros(data_object.shape[1])
        n = 0
        for column in column_num:
            norm1 = np.linalg.norm(data_object[column], ord=1)
            norm2 = np.linalg.norm(data_object[column], ord=2)
            normInf = np.linalg.norm(data_object[column], ord=np.inf)
            new_data1[n] = norm1
            new_data2[n] = norm2
            new_data3[n] = normInf
            n += 1
        static = pd.DataFrame(columns=['norm1', 'norm2', 'normInf'],
                              data=list(zip(new_data1, new_data2, new_data3)))
        static.index = column_num
        return static

    # 计算数据的列之间的相关系数
    def data_corr(self):
        num_column = self.__data_frame.mean().index
        data_object = self.__data_frame[num_column]
        dcorr = data_object.corr()
        return dcorr

    # 计算数据的列之间的协方差
    def data_cov(self):
        num_column = self.__data_frame.mean().index
        data_object = self.__data_frame[num_column]
        dcov = data_object.cov()
        return dcov

    # 计算数据的列的偏度
    def data_skew(self):
        num_column = self.__data_frame.mean().index
        data_object = self.__data_frame[num_column]
        skew = stats.skew(data_object)
        dskew = pd.DataFrame(skew, columns=['skew'], index=num_column)
        return dskew

    # 计算数据的列的峰度
    def data_kurtosis(self):
        num_column = self.__data_frame.mean().index
        data_object = self.__data_frame[num_column]
        kurtosis = stats.kurtosis(data_object)
        dkurtosis = pd.DataFrame(kurtosis, columns=['kurtosis'], index=num_column)
        return dkurtosis
