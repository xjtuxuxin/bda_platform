#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : PreprocessTestCase.py
# @Author: linasun
# @Date  : 2019/7/15
# @Desc  : 数据预处理测试用例:随机抽样、bootstrap抽样、KS抽样、离散化
from algorithmproc.datasource.FileReadCSV import *
from algorithmproc.preprocess.DataConvertSampleRand import *
from algorithmproc.preprocess.DataConvertSampleBootstrap import *
from algorithmproc.preprocess.DataConvertSampleKS import *
from algorithmproc.preprocess.DataConvertDiscreteCut import *
from algorithmproc.preprocess.DataConvertStandardScale import *

# 随机抽样的参数设置
pra_rand = {
    "nRow": 10,
    "Frac": None,
    "Replace": False,
    "Seed": None
}

# bootstrap抽样参数设置
pra_boot = {
    "BootNum": 10,
    "Sample": 5

}

# 数据离散化参数设置
pra_cut = [{"name": "Fare", "method": "aequilate", "para": 3},
           {"name": "Age", "method": "selfdefine", "para": [1, 100]}]

# 数据标准化参数设置
pra_scale = [{"name": "Fare", "method": "decimal"},
             {"name": "Age", "method": "decimal"}]

pra_data1 = {
    "filePath": "E:/data/testself.csv",
    "segment": ",",
    "firstRowNames": True
}

pra_data2 = {
    "filePath": "C:/Users/lixing/Desktop/train.csv",
    "segment": ",",
    "firstRowNames": True
}


# 读取数据
def file_read_csv_test_data1():
    csv_req = FileReadCSVRequest(pra_data1)
    resp = csv_req.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "01"].data_frame


def file_read_csv_test_data2():
    csv_req = FileReadCSVRequest(pra_data2)
    resp = csv_req.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "01"].data_frame


def sample_rand(dataframe):
    # sample_data = DataSampleRandRequest(dataframe,{"nRow": 5, "Frac": None, "Replace": False,"Seed": None})
    sample_data = DataSampleRandRequest(dataframe, pra_rand)
    resp = sample_data.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "02"].data_frame


def sample_bootstrap(dataframe):
    sample_data = DataSampleBootstrapRequest( pra_boot,dataframe)
    resp = sample_data.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "01"].data_frame


def sample_ks(dataframe):
    sample_data = DataSampleKSRequest( {"Sample": 2},dataframe)
    resp = sample_data.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "02"].data_frame


def data_cut(dataframe):
    cut_data = DataDiscreteCutRequest(dataframe, pra_cut)
    resp = cut_data.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "02"].data_frame


def data_scale(dataframe):
    scale_data = DataStandardScaleRequest(pra_scale,dataframe)
    resp = scale_data.algorithm_process()
    return resp[OUTPUT_PORT_PREFIX + "02"].data_frame


def __main__():
   # data1 = file_read_csv_test_data1()
    data2 = file_read_csv_test_data2()

    print("----------scale-----------")
    scale = data_scale(data2)
    print(scale)

    # sample_data = sample_bootstrap(data2)  # 数据bootstrap采样
    # print("----bootstrap_sample-----")
    # print(sample_data)
    # print("-------cut---------------")
    # cut = data_cut(data2)  # 数据离散化处理
    # print(cut)
    # sample_ksdata = sample_ks(data2)  # 数据KS采样
    # print("--------ks_sample--------")
    # print(sample_ksdata)


    # sample_data = sample_bootstrap(data2)  # 数据bootstrap采样
    # print("----bootstrap_sample-----")
    # print(sample_data)


    print("----------scale-----------")
    scale = data_scale(data2)
    print(scale)
"""
    sample_ksdata = sample_ks(data1)  # 数据KS采样
    print("--------ks_sample--------")
    print(sample_ksdata)

    sample_data = sample_bootstrap(data1)  # 数据bootstrap采样
    print("----bootstrap_sample-----")
    print(sample_data)
    
    print("-------cut---------------")
    cut = data_cut(data2)  # 数据离散化处理
    print(cut)

    print("----------scale-----------")
    scale = data_scale(data2)
    print(scale)
"""

# 执行程序
__main__()
