#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ModelSaveEntity.py
# @Author: xin_xu
# @Date  : 2020/4/9
# @Desc  : 用来保存模型信息到redis中


class ModelSaveEntity:

    def __init__(self, model_param_name=None, model_param_desc=None, model_type=None, model_uri=None):
        self.__model_param_name = model_param_name
        self.__model_param_desc = model_param_desc
        self.__model_type = model_type
        self.__model_uri = model_uri

    @property
    def model_param_name(self):
        return self.__model_param_name

    @property
    def model_param_desc(self):
        return self.__model_param_desc

    @property
    def model_type(self):
        return self.__model_type

    @property
    def model_uri(self):
        return self.__model_uri
