#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataFrameValueDetection.py
# @Author: huan_liu
# @Date  : 2019/10/31
# @Desc  : 检查dataframe值的类

import catboost as cb
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# 二分类CatBoost模型
class DataFrameValueDetection:
    def __init__(self, data):

        self.__data_frame = data

    #检查是否含有负数列，并返回列名

    def GetDFHasNegative(self):

        # 查找一行中是否有数据小于0,若有，返回该数据所在的列名
        cols = []
        for j in range(0, len(self.__data_frame.index)):  # 遍历每行
            try:
                # 查找一行中是否有数据小于0,若有，返回该数据所在的列名
                col = [x for i, x in enumerate(self.__data_frame.columns) if float(self.__data_frame.iat[j, i]) < 0]
                cols = cols +col
            except:

                print("Has String")

        if len(cols)!=0:
            new_cols = list(set(cols))
        else:
            new_cols = []

        return new_cols

    def GetCategoryCol(self,featurecol):

        CatCol = []
        for c in featurecol:
            if c in self.__data_frame.columns:
                if  self.__data_frame[c].dtype == object:
                    #获取c在featurecol中的索引，0开始
                    num = featurecol.index(c)
                    CatCol.append(num)
        return CatCol