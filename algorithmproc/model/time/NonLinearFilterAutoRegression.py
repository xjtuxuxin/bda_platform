#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : NonLinearFilterAutoRegression.py
# @Author: linasun
# @Date  : 2020/6/3
# @Desc  : NonLinearFilterAutoRegression求解时间序列模型

from algorithmlibs.modellib.autoregression.AutoRegressionWithNonLinearFilter import AutoRegressionWithNonLinearFilter
from algorithmproc.model.model_train.ModelTrainInside import *
from common.ModelParamters import *


class NonLinearFilterAutoRegressionRequest:

    def __init__(self, parameter, ArrayEntity):

        self.__array_frame = ArrayEntity.array
        self.__other_param = ArrayEntity.other_param

        self.__tau = int(parameter["tau"])  # 重构时延
        self.__m = int(parameter["m"])  # 重构维数
        self.__p = int(parameter["p"])  # Volterra级数阶数
        self.__key = parameter["key"]  # 正则化类型

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        # 当前模型参数值
        model_current_paramters = dict()
        model_current_paramters["tau"] = self.__tau
        model_current_paramters["m"] = self.__m
        model_current_paramters["p"] = self.__p
        model_current_paramters["key"] = self.__key

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            nonlinearfilterautoregressionmodel = AutoRegressionWithNonLinearFilter(
                tau=self.__tau,
                m=self.__m,
                p=self.__p,
                key=self.__key,
            )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 模型训练
        Automodel = AutoRegressionWithNonLinearFilter(tau=self.__tau, m=self.__m, p=self.__p, key=self.__key
                                                      ).fit(self.__array_frame)

        # 定义模型名称
        model_name = "NonSparseLinearAutoRegression"

        # 定义模型类别
        model_type = AUTOREGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = AutoRegressionWithNonLinearFilterParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        out_model_entity = ModelEntity(model=Automodel, model_name=model_name, model_type=model_type,
                                       model_predict_label_method=model_predict_label_method,
                                       model_predict_proba_method=model_predict_proba_method,
                                       model_fit_params=fit_params,
                                       model_paramters_space=model_parameters,
                                       model_current_paramters=model_current_paramters)

        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
