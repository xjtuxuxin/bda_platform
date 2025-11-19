#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertAttributeRename.py
# @Author: lixing
# @Date  : 2019/7/11
# @Desc  :属性重命名
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity


class DataConvertAttributeRenameRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        for column in self.__parameters:
            attribute = column["name"]
            new_attribute = column["newname"]
            self.__data_frame = self.__data_frame.rename(columns={attribute:new_attribute})

        # 定义返回结果:o1定义原始的数据输出，o2定义过滤后的结果输出
        output_map = {}

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map