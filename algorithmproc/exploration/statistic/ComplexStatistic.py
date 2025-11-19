#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BasicStatistic.py
# @Author: linasun
# @Date  : 2019/7/9
# @Desc  : 计算数据列的复杂统计量，包括：相关系数、协方差

from dataprocentity.DataFrameEntity import DataFrameEntity
from algorithmlibs.statisticslib.BastatisticsLib import BasicStatisticsLib
from common.ConstVariables import *
import pandas as pd
import numpy as np


class ComplexStatisticRequest:

    def __init__(self, data_frame, parameter):
        self.__data_frame = data_frame
        self.__para = parameter

    def algorithm_process(self):
        statistic = BasicStatisticsLib(self.__data_frame)
        dcount = statistic.data_count()
        dnorm = statistic.data_norm()
        dcorr = statistic.data_corr()
        dcov = statistic.data_cov()
        if self.__para == '':
            print("Please key in COUNT,NORM,CORR or COV")
        if self.__para == 'COUNT':
            Static = pd.DataFrame({'COUNT': dcount})
        if self.__para == 'NORM':
            Static = dnorm
        if self.__para == 'CORR':
            Static = dcorr
        if self.__para == 'COV':
            Static = dcov

        # 定义返回结果:o1 定义原始的数据输出
        output_map = {}
        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        # 定义返回结果:o2 定义数据的统计量输出
        output_port_02 = DataFrameEntity(Static, Static.shape, Static.columns)
        output_map[OUTPUT_PORT_PREFIX + "02"] = output_port_02
        return output_map
