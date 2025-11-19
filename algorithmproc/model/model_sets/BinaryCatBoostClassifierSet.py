#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryCatBoostClassifierSet.py
# @Author: huan_liu
# @Date  : 2019/7/3
# @Desc  : 二分类CatBoost

import catboost as cb
from common.ConstVariables import *
from dataprocentity.ModelEntity import *
from sklearn.model_selection import train_test_split
from common.ConstVariables import *
from Utils.NpEncoder import *

# 二分类CatBoost模型
class BinaryCatBoostClassifierSetRequest:

    def __init__(self, parameter):

        self.__loss_function = parameter["loss_function"]  # 二分类选Logloss
        self.__eval_metric = parameter["eval_metric"]
        self.__bootstrap_type = parameter["bootstrap_type"]
        self.__leaf_estimation_method = parameter["leaf_estimation_method"]
        self.__iterations = int(parameter["iterations"])
        self.__learning_rate = float(parameter["learning_rate"])
        self.__depth = int(parameter["depth"])
        self.__min_data_in_leaf = int(parameter["min_data_in_leaf"])
        self.__max_leaves = int(parameter["max_leaves"])
        self.__l2_leaf_reg = float(parameter["l2_leaf_reg"])
        # 是否在训练时使用验证集

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 设置模型参数
        try:
            cbmodel = cb.CatBoostClassifier(
                iterations=self.__iterations,
                eval_metric=self.__eval_metric,
                bootstrap_type=self.__bootstrap_type,
                leaf_estimation_method=self.__leaf_estimation_method,
                learning_rate=self.__learning_rate,
                depth=self.__depth,
                min_data_in_leaf=self.__min_data_in_leaf,
                max_leaves=self.__max_leaves,
                l2_leaf_reg=self.__l2_leaf_reg
            )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "BinaryCatBoostClassifier"

        # 定义模型类别
        model_type = BINARY_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义用于autoML的参数列表

        model_parameters = {
            "iterations": {
                "now_value": self.__iterations,
                "type": "Int",
                "range": [1, MAX_INT],
                "auto_state": "T"
            },
            "eval_metric": {
                "now_value": self.__eval_metric,
                "type": "String",
                "range": ['Logloss', 'CrossEntropy', 'Precision', 'Recall', 'F1', 'BalancedAccuracy', 'BalancedErrorRate', 'MCC',
                          'Accuracy', 'CtrFactor', 'AUC', 'BrierScore', 'HingeLoss', 'ZeroOneLoss', 'Kappa', 'WKappa',
                          'LogLikelihoodOfPrediction'],
                "auto_state": "F"
            },
            "bootstrap_type": {
                "now_value": self.__bootstrap_type,
                "type": "String",
                "range": ['Bayesian', 'Bernoulli', 'MVS', 'No'],
                "auto_state": "T"
            },
            "leaf_estimation_method": {
                "now_value": self.__leaf_estimation_method,
                "type": "String",
                "range": ['Newton', 'Gradient'],
                "auto_state": "T"
            },
            "learning_rate": {
                "now_value": self.__learning_rate,
                "type": "Float",
                "range": [0.0, MAX_FLOAT],
                "auto_state": "T"
            },
            "depth": {
                "now_value": self.__depth,
                "type": "Int",
                "range": [1, MAX_INT],
                "auto_state": "T"
            },
            "min_data_in_leaf": {
                "now_value": self.__min_data_in_leaf,
                "type": "Int",
                "range": [0, MAX_INT],
                "auto_state": "T"
            },
            "max_leaves": {
                "now_value": self.__max_leaves,
                "type": "Int",
                "range": [1, MAX_INT],
                "auto_state": "T"
            },
            "l2_leaf_reg": {
                "now_value": self.__l2_leaf_reg,
                "type": "Float",
                "range": [0.01, MAX_FLOAT],
                "auto_state": "T"
            }
        }

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:",model_parameters_json)
        # 定义模型预测函数名称，直接输出label

        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = ModelEntity(cbmodel, model_name, model_type, None, None,
                                     model_predict_label_method, model_predict_proba_method, fit_params,model_parameters=model_parameters_json)
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
