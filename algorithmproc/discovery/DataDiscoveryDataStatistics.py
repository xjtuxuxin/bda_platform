#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryDataStatistics.py
# @Author: lixing
# @Date  : 2019/7/8
# @Desc  : 计算数据列的基本统计量，包括：均值、标准差、最值、次序统计量

from algorithmlibs.statisticslib.BastatisticsLib import BasicStatisticsLib
import pandas as pd
from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *


# 数据基本统计量
class DataDiscoveryDataStatistics:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameter = parameter

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        try:
            # 获取选中列名,根据选中列将将数值型列与字符型列区分
            columns = []
            for column in self.__parameter:
                column_name = column['name']
                columns.append(column_name)

            # 根据选中列名获取选中列源数据
            new_data_frame = self.__data_frame[columns]

            # 根据源数据计算统计值
            statistic = BasicStatisticsLib(new_data_frame)
            mean = statistic.data_mean()
            median = statistic.data_median()
            std = statistic.data_std()
            quarter = statistic.data_quant(0.25)
            a_half = statistic.data_quant(0.5)
            three_quarters = statistic.data_quant(0.75)
            d_min = statistic.data_min()
            d_max = statistic.data_max()
            d_skew = statistic.data_skew()
            d_norm = statistic.data_norm()
            d_kurtosis = statistic.data_kurtosis()
            attribute = pd.DataFrame(columns=['attribute'],
                                     data=list(zip(new_data_frame.select_dtypes(exclude=object).columns.values)), index=mean.index)
            static1 = pd.DataFrame(columns=['mean', 'median', 'var', 'min', '25%', '50%', '75%', 'max'],
                                   data=list(zip(mean, median, std, d_min, quarter, a_half, three_quarters, d_max)))
            static1.index.name = 'Object'
            static1.index = mean.index
            static = pd.concat([attribute, static1, d_skew, d_kurtosis, d_norm], axis=1).to_json(orient='records')
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_04"
            return output_map


        output_port_01 = DisplayEntity(static)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
