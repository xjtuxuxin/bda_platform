#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : KernelRidgeRegression.py
# @Author: huan_liu
# @Date  : 2019/7/12
# @Desc  : 核岭 回归

from sklearn.kernel_ridge import KernelRidge
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# 核岭 回归模型
class KernelRidgeRegressionRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame
        self.__alpha = float(parameter["alpha"])  # 误差项惩罚系数
        self.__kernel = parameter["kernel"]  # 指定要在算法中使用的内核类型。默认rbf
        if parameter["gamma"] == "None":
            self.__gamma =NONE
        else:
            self.__gamma = float(parameter["gamma"])
        self.__degree = float(parameter["degree"])
        self.__coef0 = float(parameter["coef0"])
        # self.__epsilon = float(parameter["epsilon"])

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["alpha"] = self.__alpha
        model_current_paramters["kernel"] = self.__kernel
        model_current_paramters["gamma"] = self.__gamma
        model_current_paramters["degree"] = self.__degree
        model_current_paramters["coef0"] = self.__coef0
        # model_current_paramters["epsilon"] = self.__epsilon

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数 http://lijiancheng0614.github.io/scikit-learn/modules/generated/sklearn.kernel_ridge.KernelRidge.html
        try:
            kernelmodel = KernelRidge(**model_current_paramters)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "KernelRidgeRegression"

        # 定义模型类别
        model_type = REGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = KernelRidgeRegressionParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称

        model_predict_label_method = PREDICT

        # 回归没有输出每一类label的概率的功能
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=kernelmodel, model_name=model_name, model_type=model_type,
                                         model_predict_label_method=model_predict_label_method,
                                         model_predict_proba_method=model_predict_proba_method,
                                         model_fit_params=fit_params,
                                         model_paramters_space=model_parameters_json,
                                         model_current_paramters=model_current_paramters_json)
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                            self.__other_param)

        out_model_entity = ModelTrainRequest(input_model_entity, input_data_entity).algorithm_process()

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