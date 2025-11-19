#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertKFlodCrossValidate.py
# @Author: huan_liu
# @Date  : 2019/10/17
# @Desc  : 对数据集做KFlod交叉验证

from dataprocentity.DataFrameEntity import *
from common.ConstVariables import *
from sklearn.preprocessing import LabelEncoder


# 数据划分
class DataConvertKFlodCrossValidateRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

        # 获取算子参数
        self.__k_state = parameter['k_state']
        self.__K = int(parameter['K'])
        self.__scoring = parameter['scoring']

    def algorithm_process(self):
        # 定义返回结果:o1定义原始的数据输出，
        output_map = {}

        # 将other_param的所有属性取出

        Cat_features_col = self.__other_param.cat_features_col
        Features_col = self.__other_param.features_col
        Label_col = self.__other_param.label_col
        Data_k_flod = self.__other_param.data_k_flod
        Data_k_flod_score = self.__other_param.data_k_flod_score

        # 对other_param中修改的属性做更改
        Data_k_flod = self.__K
        Data_k_flod_score = self.__scoring

        # 创建新的other_param
        otherParameter = ParameterEntity(cat_features_col=Cat_features_col, features_col=Features_col,
                                         label_col=Label_col, data_k_flod=Data_k_flod,
                                         data_k_flod_score=Data_k_flod_score)

        # 设置DataFrame的属性角色，包含类别列，特征列，标签列
        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                         otherParameter)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
