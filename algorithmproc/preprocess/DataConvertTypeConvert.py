#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertTypeConvert.py
# @Author: lixing
# @Date  : 2019/7/11
# @Desc  :数据类型转变
from common.ConstVariables import *
from dataprocentity.DataFrameEntity import DataFrameEntity
from Utils.FrameworkLogger import logger
from algorithmlibs.preprocesslib.DataFrameValueDetection import *

class DataConvertTypeConvertRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        output_map = {}
        for column in self.__parameters:
            attribute = column["name"]
            types = column["type"]
            try:
                self.__data_frame[attribute] = self.__data_frame[attribute].astype(DATA_FRAME_COLUMN_TYPE_CONVERTER_TO_DATA_TYPE[types])
            except Exception as e:
                logger.error(e)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_01"
                return output_map
        print(self.__data_frame.dtypes)

        label_col = self.__other_param.label_col
        new_feature_col =[i for i in  list(self.__data_frame.columns) if i not in label_col]
        new_cat_features = DataFrameValueDetection(data=self.__data_frame).GetCategoryCol(featurecol=new_feature_col)

        data_k_flod = self.__other_param.data_k_flod
        data_k_flod_score = self.__other_param.data_k_flod_score

        newOtherParameter = ParameterEntity(cat_features_col=new_cat_features, features_col=new_feature_col,
                                            label_col=label_col, data_k_flod=data_k_flod,
                                            data_k_flod_score=data_k_flod_score)

        # 定义返回结果:o1定义原始的数据输出，o2定义过滤后的结果输出

        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape,
                                         self.__data_frame.columns, newOtherParameter)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
