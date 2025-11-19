#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BigDataReadHiveRequest.py
# @Author: xin_xu
# @Date  : 2020/3/24
# @Desc  : 读取hive数据源

from pyhive import hive
import pandas as pd
from Utils.FrameworkLogger import logger
from common.ConstVariables import *
from Utils.ValidateUtils import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *


# 读取Hive文件
class BigDataReadHiveRequest:

    def __init__(self, parameter):
        self.__host = parameter["host"]
        self.__port = int(parameter["port"])
        self.__user = parameter["user"]
        self.__database = parameter["database"]
        self.__sqlQuery = parameter["sqlQuery"]
        self.__coreSitePath = parameter["coreSitePath"]
        self.__hdfsSitePath = parameter["hdfsSitePath"]
        self.__hiveSitePath = parameter["hiveSitePath"]

    def algorithm_process(self):
        # 定义返回结果:o1端口定义解析到的数据data_frame
        output_map = {}

        # 判断参数是否为空
        if is_empty_string(self.__host) is True or is_empty_string(self.__port) is True or \
            is_empty_string(self.__user) is True or is_empty_string(self.__database) is True or \
            is_empty_string(self.__sqlQuery) is True:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_09_01"
            return output_map

        # 判断ip是否合法
        if is_ip(self.__host) is False:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_09_02"
            return output_map

        # 判断端口是否合法
        if is_positive_integer(str(self.__port)) is False:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_09_03"
            return output_map

        # 文件是否为xml格式的文件
        if len(self.__coreSitePath) < 5 or self.__coreSitePath[-3:].lower() != "xml" or \
           len(self.__hdfsSitePath) < 5 or self.__hdfsSitePath[-3:].lower() != "xml" or \
           len(self.__hiveSitePath) < 5 or self.__hiveSitePath[-3:].lower() != "xml":
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_09_04"
            return output_map

        # 所有的数据
        data_frame = None
        try:
            conn = hive.Connection(host=self.__host, port=self.__port, username=self.__user, database=self.__database)
            cursor = conn.cursor()
            cursor.execute(self.__sqlQuery)
            columns = [col[0] for col in cursor.description]
            result = [dict(zip(columns, row)) for row in cursor.fetchall()]
            data_frame = pd.DataFrame(result)
            data_frame.columns = columns
        except Exception as e:
            logger.error(e)
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_09_05"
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
