#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BasicStatistic.py
# @Author: linasun
# @Date  : 2019/7/8
# @Desc  : 计算数据列的基本统计量，包括：均值、标准差、最值、次序统计量

from dataprocentity.DataFrameEntity import DataFrameEntity
from algorithmlibs.statisticslib.BastatisticsLib import BasicStatisticsLib
from common.ConstVariables import *
import pandas as pd


class BasicStatisticRequest:

    def __init__(self, data_frame):
        self.__data_frame = data_frame

    def algorithm_process(self):
        statistic = BasicStatisticsLib(self.__data_frame)
        mean = statistic.data_mean()
        median = statistic.data_median()
        std = statistic.data_std()
        quantfourth = statistic.data_quant(0.25)
        quantsecond = statistic.data_quant(0.5)
        quantseventh = statistic.data_quant(0.75)
        dmin = statistic.data_min()
        dmax = statistic.data_max()
        dskew = statistic.data_skew()
        #   dskew.columns = 'skew'
        dkurtosis = statistic.data_kurtosis()
        #   dkurtosis.columns = 'kurtosis'
        Static1 = pd.DataFrame(columns=['mean', 'median', 'var', 'min', '25%', '50%', '75%', 'max'],
                               data=list(
                                   zip(mean, median, std, dmin, quantfourth, quantsecond, quantseventh, dmax)))
        Static1.index.name = 'Object'
        Static1.index = mean.index
        Static = pd.concat([Static1, dskew, dkurtosis], axis=1)

        # 定义返回结果:o1 定义原始的数据输出
        output_map = {}
        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        # 定义返回结果:o2 定义数据的统计量输出
        output_port_02 = DataFrameEntity(Static, Static.shape, Static.columns)
        output_map[OUTPUT_PORT_PREFIX + "02"] = output_port_02
        return output_map
