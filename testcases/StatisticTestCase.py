#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataSourceTestCase.py
# @Author: linasun
# @Date  : 2019/7/8
# @Desc  : 基本统计量测试用例
import pandas as pd
pd.set_option('display.max_columns', 1000)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 1000)
from algorithmproc.exploration.statistic.BasicStatistic import *
from algorithmproc.exploration.statistic.ComplexStatistic import *
from algorithmproc.datasource.FileReadCSV import *


def file_read_csv_test():
    csv_req = FileReadCSVRequest(
        {"filePath": "C:/Users/lixing/Desktop/train.csv", "segment": ",", "firstRowNames": True})

    resp = csv_req.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "01"].data_frame


def calculate_statistic_basic(dataframe):
    statistic = BasicStatisticRequest(dataframe)
    resp = statistic.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "02"].data_frame


def calculate_statistic_complex(dataframe):
    statistic = ComplexStatisticRequest(dataframe, 'NORM')
    resp = statistic.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "02"].data_frame


# 测试主程序
def __main__():
    data = file_read_csv_test()
    print(data)

    statis_basic = calculate_statistic_basic(data)
    statis_complex = calculate_statistic_complex(data)
    pd.set_option('display.max_columns', None)
    print("----------------basic statistic--------------")
    print(statis_basic)
    print(statis_basic.dtypes)
    print("----------------complex statistic--------------")
    print(statis_complex)


# 执行程序
__main__()
