#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertPropertyRoleSetting.py
# @Author: huan_liu
# @Date  : 2019/7/18
# @Desc  : 设置DataFrame的属性角色，包含类别列，特征列，标签列

from dataprocentity.DataFrameEntity import *
from common.ConstVariables import *
from dataprocentity.ParameterEntity import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *

# 数据划分
class DataFramePropertyRoleSettingRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__catFeaturesCol = parameter["catFeaturesCol"]
        self.__featuresCol = parameter["featuresCol"]
        self.__labelCol = parameter["labelCol"]
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果:o1定义原始的数据输出，
        output_map = {}

        # 将other_param的所有属性取出

        # Cat_features_col = self.__other_param.cat_features_col
        # Features_col = self.__other_param.features_col
        # Label_col = self.__other_param.label_col
        Data_k_flod = self.__other_param.data_k_flod
        Data_k_flod_score = self.__other_param.data_k_flod_score

        # 对other_param中修改的属性做更改
        Cat_features_col = DataFrameValueDetection(data=self.__data_frame).GetCategoryCol(featurecol=self.__featuresCol)
        Features_col = self.__featuresCol
        Label_col = self.__labelCol

        #创建新的other_param
        otherParameter = ParameterEntity(cat_features_col=Cat_features_col, features_col=Features_col,
                                         label_col=Label_col,data_k_flod = Data_k_flod, data_k_flod_score = Data_k_flod_score)
        # 设置DataFrame的属性角色，包含类别列，特征列，标签列
        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                         otherParameter)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
