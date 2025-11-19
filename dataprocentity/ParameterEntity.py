#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ParameterEntity.py
# @Author: lixing
# @Date  : 2019/10/18
# @Desc  :
class ParameterEntity:

    def __init__(self, cat_features_col=None, features_col=None, label_col=None,data_k_flod=None, data_k_flod_score =None):
        self.__cat_features_col = cat_features_col
        self.__features_col = features_col
        self.__label_col = label_col
        self.__data_k_flod = data_k_flod
        self.__data_k_flod_score = data_k_flod_score

    @property
    def cat_features_col(self):
        return self.__cat_features_col

    @property
    def features_col(self):
        return self.__features_col

    @property
    def label_col(self):
        return self.__label_col

    @property
    def data_k_flod(self):
        return self.__data_k_flod

    @property
    def data_k_flod_score(self):
        return self.__data_k_flod_score
