#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertDataFilter.py
# @Author: xin_xu
# @Date  : 2019/6/29
# @Desc  : 数据转换-数据过滤
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
import pandas as pd
from Utils.ValidateUtils import *


class DataConvertDataFilterRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        query_condition = ""
        new_value = ""
        # 定义返回结果
        output_map = {}
        for column in self.__parameters:
            column_name = column["name"]
            condition = column["condition"]
            value = column["value"]
            if is_number(value):
                new_value = value
            else:
                new_value = "'" + value + "'"
            if condition == DIGITAL_EQUAL or condition == DIGITAL_NOT_EQUAL or condition == DIGITAL_GREATER_THAN or condition == DIGITAL_GREATER_EQUAL_THAN \
                    or condition == DIGITAL_LESS_THAN or condition == DIGITAL_LESS_EQUAL_THAN or condition == CHAR_EQUAL:
                query_condition += column_name + condition + new_value + "&"
                # 多了一个&字符
            if condition == CHAR_CONTAINS:
                query_condition += column_name + ".str.contains"+"(\""+value+"\")" + "&"
            if condition == CHAR_START_WITH:
                query_condition += column_name + ".str.startswith"+"(\""+value+"\")" + "&"
            if condition == CHAR_END_WITH:
                query_condition += column_name + ".str.endswith"+"(\""+value+"\")" + "&"
        query_condition = query_condition[:-1]
        
        # 数据过滤
        try:
            new_data_frame = self.__data_frame.query(query_condition, engine='python')
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_07"
            return output_map

        output_port_01 = DataFrameEntity(new_data_frame, new_data_frame.shape, new_data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
