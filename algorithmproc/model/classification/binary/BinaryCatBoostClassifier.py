#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryCatBoostClassifierSet.py
# @Author: huan_liu
# @Date  : 2019/7/3
# @Desc  : 二分类CatBoost

import catboost as cb
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# 二分类CatBoost模型
class BinaryCatBoostClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):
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

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["iterations"] = self.__iterations
        model_current_paramters["eval_metric"] = self.__eval_metric
        model_current_paramters["bootstrap_type"] = self.__bootstrap_type
        model_current_paramters["leaf_estimation_method"] = self.__leaf_estimation_method
        model_current_paramters["learning_rate"] = self.__learning_rate
        model_current_paramters["depth"] = self.__depth
        model_current_paramters["min_data_in_leaf"] = self.__min_data_in_leaf
        model_current_paramters["max_leaves"] = self.__max_leaves
        model_current_paramters["l2_leaf_reg"] = self.__l2_leaf_reg
        model_current_paramters["loss_function"] = self.__loss_function
        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            cbmodel = cb.CatBoostClassifier(**model_current_paramters,logging_level = 'Silent')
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

        # 定义当前算法的参数空间
        model_parameters = BinaryCatBoostClassifierParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=cbmodel, model_name=model_name, model_type=model_type,
                                                          model_predict_label_method=model_predict_label_method,
                                                          model_predict_proba_method=model_predict_proba_method,
                                                          model_fit_params=fit_params,
                                                          model_paramters_space=model_parameters_json,
                                                          model_current_paramters=model_current_paramters_json)
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)


        out_model_entity = ModelTrainRequest(input_model_entity,input_data_entity).algorithm_process()

        # 判断返回的模型是否是None
        if out_model_entity.model == None:

            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_10"
            return output_map


        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
