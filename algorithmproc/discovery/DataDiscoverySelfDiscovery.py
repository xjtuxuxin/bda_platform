#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoverySelfDiscovery.py
# @Author: lixing
# @Date  : 2019/7/13
# @Desc  :自主探索

from algorithmlibs.preprocesslib.DataFrameValueDetection import *
from dataprocentity.DisplayEntity import DisplayEntity


class DataDiscoverySelfDiscovery:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter

    def algorithm_process(self):
        attributes = []
        dimension_column = []
        select_json =[]
        for column in self.__parameters:
            attribute = column["name"]
            attributes.append(attribute)
            if column['type'] == "STRING":
                dimension_column.append({'Column': column["name"], 'Type': "STRING"})
            else:
                dimension_column.append({'Column': column["name"], 'Type': "VALUE"})
        new_data_frame = self.__data_frame[attributes]
        each_output_data = dict()
        each_output_data["dimension"] = dimension_column
        each_output_data["data"] = new_data_frame.to_json(orient='records')
        select_json.append(each_output_data)
        # 定义返回结果
        output_map = {}

        output_port_01 = DisplayEntity(select_json)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
