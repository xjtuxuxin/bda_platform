#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertAttibuteSelect.py
# @Author: lixing
# @Date  : 2019/7/13
# @Desc  :筛选属性
from dataprocentity.DataFrameEntity import DataFrameEntity
from common.ConstVariables import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *


class DataConvertAttributeSelectRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__parameters = parameter
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        attributes = []
        for column in self.__parameters:
            attribute = column["name"]
            attributes.append(attribute)
        new_data_frame = self.__data_frame[attributes]

        label_col = self.__other_param.label_col
        new_feature_col = [i for i in list(new_data_frame.columns) if i not in label_col]
        new_cat_features = DataFrameValueDetection(data=new_data_frame).GetCategoryCol(featurecol=new_feature_col)

        data_k_flod = self.__other_param.data_k_flod
        data_k_flod_score = self.__other_param.data_k_flod_score

        newOtherParameter = ParameterEntity(cat_features_col=new_cat_features, features_col=new_feature_col,
                                            label_col=label_col, data_k_flod=data_k_flod,
                                            data_k_flod_score=data_k_flod_score)
        # 定义返回结果
        output_map = {}

        output_port_01 = DataFrameEntity(new_data_frame, new_data_frame.shape,
                                         new_data_frame.columns, newOtherParameter)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
