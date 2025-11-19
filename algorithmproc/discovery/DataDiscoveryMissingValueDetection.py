#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryMissingValueDetection.py
# @Author: lixing
# @Date  : 2019/7/8
# @Desc  : 卡方检验


from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
from algorithmlibs.discoverylib.ChiSquareTest import *
import json
from Utils.NpEncoder import *

# 卡方检验


class DataDiscoveryMissingValueDetection:

    def __init__(self, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame

    def algorithm_process(self):
        detection_json = []
        value = self.__data_frame.isnull().sum()
        for i, v in value.items():
            detect_json = dict()
            detect_json["attribute"] = i
            detect_json["missing_values"] = v
            detection_json.append(detect_json)

        # 定义返回结果
        output_map = {}
        output_port_01 = DisplayEntity(json.dumps(detection_json, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
