#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ModelEntity.py
# @Author: huan_liu
# @Date  : 2019/7/4
# @Desc  : 此类用来描述训练的模型的结构，所有返回的model都以此类来承载


class ModelEntity:

    def __init__(self,
                 model=None,
                 model_name=None,
                 model_type=None,
                 model_predict_label_method=None,
                 model_predict_proba_method=None,
                 model_paramters_space = None,
                 model_current_paramters=None,
                 model_fit_params=None,

                 model_data_frame = None,
                 model_feature_col=None,
                 model_label_col=None,
                 model_categroy_col=None,

                 model_k_flod=None,
                 model_k_flod_score=None,
                 model_k_flod_evaluation=None,
                 model_k_flod_evaluation_detail=None,
                ):

        # 模型结构参数
        self.__model = model  # 当前的模型
        self.__model_name = model_name  # 模型名称
        self.__model_type = model_type  # 模型类型（二/多分类、回归、聚类）
        self.__model_predict_label_method = model_predict_label_method  # 模型预测标签方法函数
        self.__model_predict_proba_method = model_predict_proba_method  # 模型预测概率方法函数
        self.__model_paramters_space = model_paramters_space,          #模型算法的参数空间，涉及每个参数的取值范围、类型、
        self.__model_current_paramters = model_current_paramters,      #当前算子参数的取值
        self.__model_fit_params = model_fit_params  # 模型fit时额外需要的输入

        self.__model_data_frame = model_data_frame #获取模型训练的数据
        self.__model_feature_col = model_feature_col  # 模型训练数据的特征列 []
        self.__model_label_col = model_label_col  # 模型训练数据的标签列 []
        self.__model_categroy_col = model_categroy_col  # 记录模型训练数据中的类别列

        self.__model_k_flod = model_k_flod  # 判断模型是否进行了K折交叉验证
        self.__model_k_flod_score = model_k_flod_score  # 记录模型经过K-flod后的评价参数 []
        self.__model_k_flod_evaluation = model_k_flod_evaluation  # K折交叉验证的指标均值和方差输出
        self.__model_k_flod_evaluation_detail = model_k_flod_evaluation_detail  # K折交叉验证的细节输出

    @property
    def model(self):
        return self.__model

    @property
    def model_name(self):
        return self.__model_name

    @property
    def model_type(self):
        return self.__model_type

    @property
    def model_feature_col(self):
        return self.__model_feature_col

    @property
    def model_label_col(self):
        return self.__model_label_col

    @property
    def model_predict_label_method(self):
        return self.__model_predict_label_method

    @property
    def model_predict_proba_method(self):
        return self.__model_predict_proba_method

    @property
    def model_fit_params(self):
        return self.__model_fit_params

    @property
    def model_k_flod_evaluation(self):
        return self.__model_k_flod_evaluation

    @property
    def model_k_flod_evaluation_detail(self):
        return self.__model_k_flod_evaluation_detail

    @property
    def model_k_flod(self):
        return self.__model_k_flod

    @property
    def model_k_flod_score(self):
        return self.__model_k_flod_score

    @property
    def model_paramters_space(self):
        return self.__model_paramters_space

    @property
    def model_current_paramters(self):
        return self.__model_current_paramters

    @property
    def model_categroy_col(self):
        return self.__model_categroy_col

    @property
    def model_data_frame(self):
        return self.__model_data_frame
