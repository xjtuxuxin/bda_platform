#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryNormalDistributionTest.py
# @Author: li_xing
# @Date  : 2019/7/8
# @Desc  : 正态分布检验

from algorithmlibs.discoverylib.KolmogorovSmirnovTest import *
from algorithmlibs.discoverylib.SkewTest import *
from algorithmlibs.discoverylib.KurtTest import *
from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
from algorithmlibs.statisticslib.BastatisticsLib import *
import json
from Utils.NpEncoder import *
# 正态分布检验


class DataDiscoveryNormalDistributionTest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        norm_json = []
        # 定义返回结果
        output_map = {}

        try:
            for column in self.__parameters:
                if column["method"] == NORMAL_DISTRIBUTION_TEST_KS_TEST:
                    attribute = column["name"]
                    alpha = float(column["alpha"])
                    ks_test = KolmogorovSmirnovTest(self.__data_frame[attribute].dropna().values)
                    statistic = BasicStatisticsLib(self.__data_frame[attribute])
                    mean = statistic.data_mean()
                    variance = statistic.data_std()
                    ks_result = ks_test.process(mean, variance, 'norm', alpha)
                    ks_obj = dict()
                    ks_obj["attribute"] = column["name"]
                    ks_obj["p"] = ks_result[0]
                    ks_obj["explain"] = ks_result[1]
                    norm_json.append(ks_obj)
                elif column["method"] == NORMAL_DISTRIBUTION_TEST_SKEW_TEST:
                    attribute = column["name"]
                    alpha = float(column["alpha"])
                    skew_test = SkewTest(self.__data_frame[attribute].dropna().values)
                    skew_result = skew_test.process(alpha)
                    skew_obj = dict()
                    skew_obj["attribute"] = column["name"]
                    skew_obj["p"] = skew_result[0]
                    skew_obj["explain"] = skew_result[1]
                    norm_json.append(skew_obj)
                elif column["method"] == NORMAL_DISTRIBUTION_TEST_KURT_TEST:
                    attribute = column["name"]
                    alpha = float(column["alpha"])
                    kurt_test = KurtTest(self.__data_frame[attribute].dropna().values)
                    kurt_result = kurt_test.process(alpha)
                    kurt_obj = dict()
                    kurt_obj["attribute"] = column["name"]
                    kurt_obj["p"] = kurt_result[0]
                    kurt_obj["explain"] = kurt_result[1]
                    norm_json.append(kurt_obj)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_07"
            return output_map

        output_port_01 = DisplayEntity(json.dumps(norm_json, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
