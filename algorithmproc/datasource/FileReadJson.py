#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FileReadCSV.py
# @Author: xin_xu
# @Date  : 2019/6/27
# @Desc  :读取JSON文件类
# 数据样例：[{"PassengerId":"1","Survived":"0"}]


import pandas as pd
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
from Utils.FrameworkLogger import logger
from Utils.ValidateUtils import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *
import pyhdfs


# 读取JSON文件
class FileReadJSONRequest:

    def __init__(self, parameter):
        if "visitType" in parameter and parameter["visitType"] == DATA_SOURCE_VISIT_TYPE_HDFS:
            self.__visitType = DATA_SOURCE_VISIT_TYPE_HDFS
            # hdfs的地址和端口
            self.__hdfsAddress = parameter["hdfsAddress"]
            self.__hdfsUserName = parameter["hdfsUserName"]
        else:
            self.__visitType = DATA_SOURCE_VISIT_TYPE_HTTP

        # 文件访问地址（文件的hdfs路径或者文件的http路径）
        self.__filePath = parameter["filePath"]

    def algorithm_process(self):
        # 定义返回结果:o1端口定义解析到的数据data_frame
        output_map = {}

        # 文件访问类型是否正确
        if self.__visitType != DATA_SOURCE_VISIT_TYPE_HTTP and self.__visitType != DATA_SOURCE_VISIT_TYPE_HDFS:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_02_01"
            return output_map

        # 如果是HDFS访问的话，判断HDFS地址和用户名
        if self.__visitType == DATA_SOURCE_VISIT_TYPE_HDFS and (
                is_empty_string(self.__hdfsAddress) is True or is_empty_string(self.__hdfsUserName) is True):
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_02_02"

        # 文件路径是否为空
        if is_empty_string(self.__filePath) is True:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_02_03"
            return output_map

        # 文件是否为CSV格式的文件
        if len(self.__filePath) < 6 or self.__filePath[-4:].lower() != "json":
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_02_04"
            return output_map

        # 所有的数据
        data_frame = None
        try:
            # 通过http链接读取文件
            if self.__visitType == DATA_SOURCE_VISIT_TYPE_HTTP:
                data_frame = pd.read_json(self.__filePath, orient='records', encoding='utf-8')
            else:  # 通过hdfs方式访问文件
                hdfs_file = pyhdfs.HdfsClient(hosts=self.__hdfsAddress, user_name=self.__hdfsUserName)
                hdfs_file_io = hdfs_file.open(self.__filePath)
                data_frame = pd.read_json(hdfs_file_io, orient='records', encoding='utf-8')
        except Exception as e:
            logger.error(e)
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_02_05"
            return output_map

        # 默认的featurecol为全部列
        features_col = list(data_frame.columns)

        # 默认的labelcol = []
        labelcol = []

        # 默认的类别col
        cat_features_col = DataFrameValueDetection(data=data_frame).GetCategoryCol(featurecol=features_col)

        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1
        output_port_01 = DataFrameEntity(data_frame, data_frame.shape, data_frame.columns,other_param = ParameterEntity(cat_features_col= cat_features_col,features_col=features_col,label_col=labelcol))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
