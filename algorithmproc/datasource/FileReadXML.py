#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FileReadCSV.py
# @Author: xin_xu
# @Date  : 2019/6/27
# @Desc  :读取XML文件
from pandas.core.frame import DataFrame
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
import urllib3
import xml.etree.ElementTree as ET
from Utils.FrameworkLogger import logger
from Utils.ValidateUtils import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *
import pyhdfs


# 读取XML文件
class FileReadXMLRequest:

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
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_04_01"
            return output_map

        # 如果是HDFS访问的话，判断HDFS地址和用户名
        if self.__visitType == DATA_SOURCE_VISIT_TYPE_HDFS and (
                is_empty_string(self.__hdfsAddress) is True or is_empty_string(self.__hdfsUserName) is True):
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_04_02"

        # 文件路径是否为空
        if is_empty_string(self.__filePath) is True:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_04_03"
            return output_map

        # 文件是否为CSV格式的文件
        if len(self.__filePath) < 5 or self.__filePath[-3:].lower() != "xml":
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_04_04"
            return output_map

        root_item = None
        # 通过http链接读取文件
        if self.__visitType == DATA_SOURCE_VISIT_TYPE_HTTP:
            http = urllib3.PoolManager();
            resp_data = http.request('get', self.__filePath)
            root_item = ET.fromstring(resp_data.data.decode())
        else:  # 通过hdfs方式访问文件
            hdfs_file = pyhdfs.HdfsClient(hosts=self.__hdfsAddress, user_name=self.__hdfsUserName)
            hdfs_file_io = hdfs_file.open(self.__filePath)
            root_item = ET.fromstring(hdfs_file_io.data.decode())

        # 所有的数据
        data_frame = None
        try:
            data_columns = self.__get_data_columns(root_item)
            data_values = self.__get_column_values(root_item, data_columns)
            data_frame = DataFrame(data_values, columns=data_columns, index=None)
        except Exception as e:
            logger.error(e)
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "00_04_03"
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

    # 获取dataframe所需的columns,允许某个item没有个别列
    def __get_data_columns(self, root):
        # 记录上一次的集合,取每一个item的并集
        total_columns = []
        for data_item in root:
            each_col = []
            for data_attr in data_item:
                each_col.append(data_attr.tag)
            u_list = list(set(total_columns).union(set(each_col)))
            total_columns = u_list
        return total_columns

    # 获取dataframe所需的values
    def __get_column_values(self, root, total_columns):
        value_list = []
        for data_item in root:
            value_item = []
            for column in total_columns:
                if data_item.find(column) is not None and data_item.find(column).text is not None:
                    value_item.append(data_item.find(column).text)
                else:
                    value_item.append('')
            value_list.append(value_item)
        return value_list
