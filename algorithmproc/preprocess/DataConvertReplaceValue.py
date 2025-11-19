#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertReplaceValue.py
# @Author: lixing
# @Date  : 2019/7/13
# @Desc  :数值替换
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from Utils.ValidateUtils import *


class DataConvertReplaceValueRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        duplicate = []
        duplicate_arr = []
        non_duplicate_arr = []
        all_arr = []
        # 定义返回结果
        output_map = {}
        for column in self.__parameters:
            attribute = column["name"]
            all_arr.append(attribute)

        for a in list(set(all_arr)):
            if all_arr.count(a) >= 2:
                duplicate.append(a)

        for column in self.__parameters:
            if column["name"] in duplicate:
                duplicate_arr.append(column)
            else:
                non_duplicate_arr.append(column)

        for duplicates in duplicate_arr:
                attribute_duplicate = duplicates["name"]
                original_value_duplicate = duplicates["original_value"]
                replace_value_duplicate = duplicates["replace_value"]
                regex_org_duplicate = duplicates["regex"]
                if is_number(original_value_duplicate):
                    if is_integer(original_value_duplicate):
                        original_value_duplicate = int(original_value_duplicate)
                    else:
                        original_value_duplicate = float(original_value_duplicate)
                if is_number(replace_value_duplicate):
                    if is_integer(replace_value_duplicate):
                        replace_value_duplicate = int(replace_value_duplicate)
                    else:
                        replace_value_duplicate = float(replace_value_duplicate)
                try:
                    self.__data_frame[attribute_duplicate].loc[self.__data_frame[attribute_duplicate] == original_value_duplicate]= replace_value_duplicate
                except Exception:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_10"
                    return output_map

        for column in non_duplicate_arr:
            attribute = column["name"]
            original_value = column["original_value"]
            replace_value = column["replace_value"]
            regex_org = column["regex"]
            if is_number(original_value):
                if is_integer(original_value):
                    original_value = int(original_value)
                else:
                    original_value = float(original_value)
            if is_number(replace_value):
                if is_integer(replace_value):
                    replace_value = int(replace_value)
                else:
                    replace_value = float(replace_value)
            if regex_org == 'True':
                regex_org = True
            else:
                regex_org = False
            try:
                self.__data_frame[attribute] = self.__data_frame[attribute].replace(original_value, replace_value, regex=regex_org)
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_10"
                return output_map

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape,
                                         self.__data_frame.columns,self.__other_param)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
