#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FileReadCSV.py
# @Author: xin_xu
# @Date  : 2019/6/27
# @Desc  :读取MySQL数据库

import pymssql
import pandas as pd
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
from Utils.FrameworkLogger import logger
from Utils.ValidateUtils import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *


# 读取MSSQL文件
class DatabaseReadMsSQLRequest:

    def __init__(self, parameter):
        self.__server = parameter["server"]
        self.__port = parameter["port"]
        self.__user = parameter["user"]
        self.__password = parameter["password"]
        self.__database = parameter["database"]
        self.__sqlQuery = parameter["sqlQuery"]

    def algorithm_process(self):
        # 定义返回结果:o1端口定义解析到的数据data_frame
        output_map = {}

        # 判断参数是否为空
        if is_empty_string(self.__server) is True or is_empty_string(self.__port) is True or \
                is_empty_string(self.__user) is True or is_empty_string(self.__password) is True or \
                is_empty_string(self.__database) is True or is_empty_string(self.__sqlQuery) is True:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_07_01"
            return output_map

        # 判断ip是否合法
        if is_ip(self.__server) is False:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_07_02"
            return output_map

        # 判断端口是否合法
        if is_positive_integer(str(self.__port)) is False:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_07_03"
            return output_map

        # 所有的数据
        data_frame = None
        try:
            conn = pymssql.connect(server=self.__server, port=int(self.__port), user=self.__user, password=self.__password,
                                   database=self.__database)
            data_frame = pd.read_sql(self.__sqlQuery, con=conn, parse_dates=None, index_col=None)
            conn.close()
        except Exception as e:
            logger.error(e)
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_07_04"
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
