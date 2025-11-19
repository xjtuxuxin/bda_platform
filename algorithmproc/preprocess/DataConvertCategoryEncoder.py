#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataConvertCategoryEncoder.py
# @Author: huan_liu
# @Date  : 2019/9/27
# @Desc  : 对数据中的类别列做编码处理，目前仅支持前接属性设置算子和后接数据划分算子

from dataprocentity.DataFrameEntity import *
from common.ConstVariables import *
from sklearn.preprocessing import LabelEncoder
from algorithmlibs.preprocesslib.DataFrameValueDetection import *

# 数据划分
class DataConvertCategoryEncoderRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__LabelEncoderCol = parameter["LabelEncoderCol"]
        self.__OneHotEncoderCol = parameter["OneHotEncoderCol"]
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):

        # 定义返回结果:o1定义原始的数据输出，
        output_map = {}
        print("\n编码前特征 : \n", self.__data_frame.columns.tolist())
        # 对使用LabelEncoder的列编码
        try:
            if len(self.__LabelEncoderCol) != ZERO:
                le = LabelEncoder()
                for i in self.__LabelEncoderCol:
                    self.__data_frame[i] = le.fit_transform(self.__data_frame[i])
            else:
                print("No LabelEncoder!")
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_01"
            return output_map

        # 对使用One-Hot的列编码
        try:
            if len(self.__OneHotEncoderCol) != ZERO:
                self.__data_frame = pd.get_dummies(data=self.__data_frame, columns=self.__OneHotEncoderCol)
            else:
                print("No OneHotEncoder!")
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_02"
            return output_map

        print("\n编码后特征 : \n", self.__data_frame.columns.tolist())

        # 重新计算编码后的特征列和标签列
        # 此处默认对原标签列的编码没有改变列名,
        try:
            newLabelCol = self.__other_param.label_col
            # 对编码后的列重新计算featurelist
            newFeatureCol = [ i for i in self.__data_frame.columns.tolist() if i not in newLabelCol]
            # for fea in self.__data_frame.columns.tolist():
            #     if fea not in newLabelCol:
            #         newFeatureCol.append(fea)

            # m默认所有的特征列都已经处理
            newCat_features = DataFrameValueDetection(data=self.__data_frame).GetCategoryCol(featurecol=newFeatureCol)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "01_01_03"
            return output_map

        # 创建新的other_param
        otherParameter = ParameterEntity(cat_features_col=newCat_features, features_col=newFeatureCol,
                                         label_col=newLabelCol, data_k_flod=self.__other_param.data_k_flod,
                                         data_k_flod_score=self.__other_param.data_k_flod_score)
        # 设置DataFrame的属性角色，包含类别列，特征列，标签列
        output_port_01 = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                         otherParameter)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
