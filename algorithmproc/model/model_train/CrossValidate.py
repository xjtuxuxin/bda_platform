#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : CrossValidate.py
# @Author: huan_liu
# @Date  : 2019/10/16
# @Desc  : 交叉验证

from common.ConstVariables import *
from dataprocentity.EvaluationEntity import EvaluationEntity
from Utils.NpEncoder import *
from dataprocentity.ModelEntity import *
from dataprocentity.DataFrameEntity import *
from sklearn.model_selection import train_test_split
from common.ConstVariables import *
from sklearn.model_selection import cross_validate
import numpy as np


# CrossValidateRequest模型
class CrossValidateRequest:

    def __init__(self, parameter, Train_model_entity, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame

        # 获取算子参数
        self.__k_state = parameter['k_state']
        self.__K = parameter['K']
        self.__scoring = parameter['scoring']

        # 获取模型信息
        self.__model = Train_model_entity.model
        self.__model_name = Train_model_entity.model_name
        self.__model_type = Train_model_entity.model_type
        self.__model_feature_col = Train_model_entity.model_feature_col
        self.__model_label_col = Train_model_entity.model_label_col
        self.__model_predict_label_method = Train_model_entity.model_predict_label_method
        self.__model_predict_proba_method = Train_model_entity.model_predict_proba_method
        self.__model_fit_params = Train_model_entity.model_fit_params
        self.__model_k_flod_evaluation = Train_model_entity.model_k_flod_evaluation
        self.__model_k_flod_evaluation_detail = Train_model_entity.model_k_flod_evaluation_detail
        self.__model_k_flod = Train_model_entity.model_k_flod  # 判断模型是否进行了K折交叉验证
        self.__model_k_flod_score = Train_model_entity.model_k_flod_score  # 记录模型经过K-flod后的评价参数 []
        self.__model_auto_ml = Train_model_entity.model_auto_ml  # 判断模型是否要进行AutoML
        self.__model_parameters = Train_model_entity.model_parameters  # 传递模型当前的参数和值（和约束）
        self.__model_auto_ml_parameters = Train_model_entity.model_auto_ml_parameters  # 经过AutoML后的参数空间

        # 获取数据信息
        self.__cat_features = data_frame_enitity.cat_features_col
        self.__featuresCol = data_frame_enitity.features_col
        self.__labelCol = data_frame_enitity.label_col

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 训练集特征和标签划分
        train_y = self.__data_frame[self.__labelCol]  # 训练集标签
        train_X = self.__data_frame[self.__featuresCol]  # 训练集特征矩阵

        # fit额外参数,为catboost和lightgbm增加指定类别列的相关信息
        if self.__model_name in MODEL_WITH_CATEGORY.keys():
            self.__model_fit_params[str(MODEL_WITH_CATEGORY[self.__model_name])] = self.__cat_features

        # #如果self.__model_fit_params是个空的字典，则设置为None
        # if len(self.__model_fit_params) == 0:
        #     self.__model_fit_params = None

        # 判断是否进行K折交叉验证
        if self.__k_state == TRUE_INT or self.__k_state == TRUE_STR:

            self.__model_k_flod = self.__K  # 判断模型是否进行了K折交叉验证
            self.__model_k_flod_score = self.__scoring  # 记录模型经过K-flod后的评价参数 []
            # 进行K折交叉验证训练
            KFoldEvaluationDetail = cross_validate(self.__model, train_X, train_y, scoring=self.__scoring, cv=self.__K,
                                                   return_train_score=False, fit_params=self.__model_fit_params)

            # K折评估结果转换
            self.__model_k_flod_evaluation_detail = json.dumps(KFoldEvaluationDetail, cls=NpEncoder)
            print('model_k_flod_evaluation_detail: ', self.__model_k_flod_evaluation_detail)

            # K折评估结果的均值和方差结果保存
            KFoldEvaluation = {}
            for score in self.__scoring:
                KFoldEvaluation[score + '_mean'] = np.mean(KFoldEvaluationDetail["test_" + score])
                KFoldEvaluation[score + '_var'] = np.var(KFoldEvaluationDetail["test_" + score])

            # KFoldEvaluation = json.dumps(KFoldEvaluation, cls=NpEncoder)
            # print('KFoldEvaluation: ', KFoldEvaluation)

            # 定义Model返回的KFlod均值方差信息
            self.__model_k_flod_evaluation = {}
            self.__model_k_flod_evaluation["k"] = self.__K
            self.__model_k_flod_evaluation["value_data"] = KFoldEvaluation
            self.__model_k_flod_evaluation = json.dumps(self.__model_k_flod_evaluation, cls=NpEncoder)
            print('model_k_flod_evaluation: ', self.__model_k_flod_evaluation)

        print("{} 模型——{}折交叉验证训练成功！".format(self.__model_name, self.__K))

        # 用全部的数据集训练

        Model = self.__model.fit(train_X, train_y, **self.__model_fit_params)

        print("{} 模型使用全量数据训练成功！".format(self.__model_name))
        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1
        # o1 定义返回的指标JSON
        output_port_01 = ModelEntity(Model,
                                     self.__model_name,
                                     self.__model_type,
                                     self.__model_feature_col,
                                     self.__model_label_col,
                                     self.__model_predict_label_method,
                                     self.__model_predict_proba_method,
                                     self.__model_fit_params,
                                     self.__model_k_flod_evaluation,
                                     self.__model_k_flod_evaluation_detail,
                                     self.__model_k_flod,
                                     self.__model_k_flod_score)

        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
