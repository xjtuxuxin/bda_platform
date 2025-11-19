#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataFrameEntity.py
# @Author: xin_xu
# @Date  : 2019/7/2
# @Desc  : 此类用来描述返回的数据的结构，所有返回的data_frame都以此类来承载
import pandas as pd

from common.ConstVariables import DATA_FRAME_COLUMN_TYPE_CONVERTER_TO_STRING_TYPE, DATA_FRAME_COLUMN_TYPE_DEFAULT
from dataprocentity.ParameterEntity import *


class DataFrameEntity:

    def __init__(self, data_frame, data_struct, column_names, other_param = ParameterEntity()):
        # 原始数据
        self.__data_frame = data_frame
        # 数据的行列,转成普通数组
        self.__dataStruct = []
        self.__dataStruct.append(data_struct[0])
        self.__dataStruct.append(data_struct[1])

        # 各个列的列名称，转成普通数据
        data_type_string = []
        self.__columnNames = []
        for column_name in column_names:
            self.__columnNames.append(column_name)
            # 获取各个列的类型，并将其转化为字符串（BOOLEAN,INT,FLOAT,STRING,DATE等）
            if DATA_FRAME_COLUMN_TYPE_CONVERTER_TO_STRING_TYPE.__contains__(str(self.__data_frame.dtypes[column_name])):
                # 获取各个列的类型，并将其转化为字符串（BOOLEAN,INT,FLOAT,STRING,DATE等）
                data_type_string.append(DATA_FRAME_COLUMN_TYPE_CONVERTER_TO_STRING_TYPE[str(self.__data_frame.dtypes[column_name])])
            else:
                # 防止其他类型
                data_type_string.append(DATA_FRAME_COLUMN_TYPE_DEFAULT)

        # 数据各个列的类型,用DataFrame表示
        self.__columnTypes = pd.DataFrame(data_type_string).T
        self.__columnTypes.columns = column_names

        # 数据中字符型特征的ID list
        self.__other_param = other_param

        # 数据中判断是否进行K折交叉验证的状态为

    @property
    def data_frame(self):
        return self.__data_frame

    @property
    def data_struct(self):
        return self.__dataStruct

    @property
    def column_names(self):
        return self.__columnNames

    @property
    def column_types(self):
        return self.__columnTypes

    @property
    def other_param(self):
        return self.__other_param
