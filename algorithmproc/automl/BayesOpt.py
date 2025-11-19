#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BayesOpt.py
# @Author: yuegd
# @Date  : 2019/10/30
# @Desc  : 贝叶斯调参

import time

from sklearn.model_selection import RandomizedSearchCV
from bayes_opt import BayesianOptimization
from common.ConstVariables import *
from dataprocentity.ModelEntity import *


class BayesOptRequest:

    def __init__(self, parameter, predict_model_entity):
        self.__predict_model = predict_model_entity
        self.__parameter = parameter

        self.__data_frame = predict_model_entity.model_data_frame
        # 模型结构参数
        self.__model = predict_model_entity.model  # 当前的模型
        self.__model_name = predict_model_entity.model_name  # 模型名称
        self.__model_type = predict_model_entity.model_type  # 模型类型（二/多分类、回归、聚类）
        self.__model_feature_col = predict_model_entity.model_feature_col  # 模型训练数据的特征列 []
        self.__model_label_col = predict_model_entity.model_label_col  # 模型训练数据的标签列 []
        self.__model_categroy_col = predict_model_entity.model_categroy_col  # 记录模型训练数据中的类别列
        self.__model_paramters_space = predict_model_entity.model_paramters_space
        self.__model_predict_label_method = predict_model_entity.model_predict_label_method
        self.__model_predict_proba_method = predict_model_entity.model_predict_proba_method
        self.__model_fit_params = predict_model_entity.model_fit_params
        self.__model_current_paramters = predict_model_entity.model_current_paramters

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        try:
            param_cv = self.__parameter['param_cv']
            param_scoring = self.__parameter['param_scoring']
            n_iter_search = self.__parameter['n_iter_search']
            param_value_grid = self.__parameter['param_value_grid']
            param_string_grid = self.__parameter['param_string_grid']

            # 训练集特征和标签划分
            train_y = self.__data_frame[self.__model_label_col[0]]  # 训练集标签
            train_X = self.__data_frame[self.__model_feature_col]  # 训练集特征矩阵
            # 将特征列和标签列的信息传入模型
            # # fit额外参数,为catboost和lightgbm增加指定类别列的相关信息
            # if self.__model_name in MODEL_WITH_CATEGORY.keys():
            #     self.__model_fit_params[str(MODEL_WITH_CATEGORY[self.__model_name])] = self.__cat_features
            param_space = dict()
            single_param_list = dict()
            for item in param_value_grid:
                param_name = item['param']
                if item['auto_state']:
                    # param_list = sp_randint('min_value', 'max_value')
                    # param_list = [item['min_value'], item['max_value']]
                    param_list = range(item['min_value'] + 1, item['max_value'])
                    param_space[param_name] = param_list
                else:
                    param = item['default_value']
                    if item['data_type'] == 'Int' and item['default_value'] == -1:
                        param = None
                    single_param_list[param_name] = param
            for item in param_string_grid:
                param_name = item['param']
                if item['auto_state']:
                    param_list = item['value_list']
                    param_space[param_name] = param_list
                else:
                    param = item['default_value']
                    single_param_list[param_name] = param
            model = self.__model.__class__(**single_param_list)
            random_search = RandomizedSearchCV(model, param_distributions=param_space, n_iter=n_iter_search, cv=param_cv,
                                               scoring=param_scoring)
            random_search.fit(train_X, train_y)

            best_model = ModelEntity(
                model=random_search.best_estimator_,
                model_name=self.__model_name,
                model_type=self.__model_type,
                model_feature_col=self.__model_feature_col,
                model_label_col=self.__model_label_col,
                model_predict_label_method=self.__model_predict_label_method,
                model_predict_proba_method=self.__model_predict_proba_method,
                model_fit_params=self.__model_fit_params,
                model_paramters_space=self.__model_paramters_space,
                model_current_paramters=self.__model_current_paramters,
                model_categroy_col=self.__model_categroy_col,
                model_data_frame=self.__data_frame
            )

            # o1 定义训练好的模型和类别
            output_port_01 = best_model
            output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        except:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_08"
        return output_map

        # def rfc_cv(n_estimators, min_samples_split, max_features, data, targets):
        #     """Random Forest cross validation.
        #     This function will instantiate a random forest classifier with parameters
        #     n_estimators, min_samples_split, and max_features. Combined with data and
        #     targets this will in turn be used to perform cross validation. The result
        #     of cross validation is returned.
        #     Our goal is to find combinations of n_estimators, min_samples_split, and
        #     max_features that minimzes the log loss.
        #     """
        #     estimator = RFC(
        #         n_estimators=n_estimators,
        #         min_samples_split=min_samples_split,
        #         max_features=max_features,
        #         random_state=2
        #     )
        #     cval = cross_val_score(estimator, data, targets,
        #                            scoring='neg_log_loss', cv=4)
        #     return cval.mean()
        #
        # def rfc_crossval(n_estimators, min_samples_split, max_features):
        #     return rfc_cv(
        #         n_estimators=int(n_estimators),
        #         min_samples_split=int(min_samples_split),
        #         max_features=max(min(max_features, 0.999), 1e-3),
        #         data=data,
        #         targets=targets,
        #     )
        #
        # optimizer = BayesianOptimization(
        #     f=svc_crossval,
        #     pbounds={"expC": (-3, 2), "expGamma": (-4, -1)},
        #     random_state=1234,
        #     verbose=2
        # )
        # optimizer.maximize(n_iter=10)


        # o1 定义训练好的模型和类别
        # output_port_01 = self.__predict_model
        # output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        # return output_map
