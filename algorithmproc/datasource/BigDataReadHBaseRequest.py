#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BigDataReadHBaseRequest.py
# @Author: xin_xu
# @Date  : 2020/3/24
# @Desc  : 读取hbase数据源
import pandas as pd
from pandas import DataFrame
from common.ConstVariables import *
import happybase
from Utils.ValidateUtils import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *


# 读取hbase文件
class BigDataReadHBaseRequest:

    def __init__(self, parameter):
        self.__host = parameter["host"]
        self.__port = int(parameter["port"])
        self.__zkQuorum = parameter["zkQuorum"]
        self.__zkClientPort = parameter["zkClientPort"]
        self.__inputTable = parameter["table"]
        self.__columnsArray = parameter["columns"]
        self.__startRowKey = parameter["startRowKey"]
        self.__endRowKey = parameter["endRowKey"]

    def algorithm_process(self):
        # 定义返回结果:o1端口定义解析到的数据data_frame
        output_map = {}

        # 参数是否为空
        if is_empty_string(self.__host) is True or is_empty_string(self.__port) is True or is_empty_string(self.__zkQuorum) is True or \
           is_empty_string(self.__zkClientPort) is True or is_empty_string(self.__inputTable) is True or is_empty_string(self.__startRowKey) is True or \
           is_empty_string(self.__endRowKey) is True:
            output_map.result = 0
            output_map.errorCode = "00_10_01"
            return output_map

        # 判断ip是否合法
        if is_ip(self.__host) is False:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_10_02"
            return output_map

        # 判断端口是否合法
        if is_positive_integer(str(self.__port)) is False:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_10_03"
            return output_map

        # 是否有字段选择
        if len(self.__columnsArray) == 0:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_10_04"
            return output_map

        # 所有的数据
        data_frame = None
        try:
            # 创建HBase的thrift链接
            connection = happybase.Connection(self.__host, port=self.__port, autoconnect=False)
            connection.open()
            table = connection.table(self.__inputTable)

            # 解析字段名称
            column_names = []
            for columnItem in self.__columnsArray:
                column_names.append(columnItem["name"])
            # 加载数据
            hbase_data = table.scan(columns=column_names, row_start=self.__startRowKey, row_stop=self.__endRowKey)

            # 将数据转dataframe
            data_list = []
            for k, d in hbase_data:
                row = []
                for columnItem in self.__columnsArray:
                    row.append(bytes.decode(d[bytes(columnItem["name"], encoding='utf8')]))
                data_list.append(row)

            data_frame = DataFrame(data_list, columns=column_names)

            # 更新数据的类型
            for columnItem in self.__columnsArray:
                data_frame[columnItem["name"]] = data_frame[columnItem["name"]].astype(
                    DATA_FRAME_COLUMN_TYPE_CONVERTER_TO_DATA_TYPE[columnItem["type"]])

        except Exception as e:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_10_05"
            return output_map

        # 默认的featurecol为全部列
        features_col = list(data_frame.columns)

        # 默认的labelcol = []
        labelcol = []

        # 默认的类别col
        cat_features_col = DataFrameValueDetection(data=data_frame).GetCategoryCol(featurecol=features_col)

        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1
        output_port_01 = DataFrameEntity(data_frame, data_frame.shape, data_frame.columns,
                                         other_param=ParameterEntity(cat_features_col=cat_features_col,
                                                                     features_col=features_col, label_col=labelcol))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
