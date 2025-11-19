#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FistaWithElasticRegression.py
# @Author: linasun
# @Date  : 2020/5/11
# @Desc  : Fista方法求解带有ElasticNet正则项的线性回归算子

from algorithmlibs.modellib.FistaRegressionWithElastic import FistaRegressionWithElastic
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *

# ElasticNetRegression
class FistaWithElasticRegressionRequest:

    def __init__(self, parameter, data_frame_enitity):

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

        # maxIter = 1000, tolerance = 1e-10, alpha=1.0, eta = 0.9, lamb = 0.95, weight = 0
        self.__max_iter = int(parameter["maxIter"])  # 迭代次数
        self.__tolerance = float(parameter["tolerance"])  # 误差阈值
        self.__alpha = float(parameter["alpha"])  # L1正则化权重
        self.__eta = float(parameter["eta"])  # 初始化步长
        self.__lamb = float(parameter["lamb"])  # 正则化参数
        # self.__weight = parameter["weight"]  # 初始化要计算的权重w

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["maxIter"] = self.__max_iter
        model_current_paramters["tolerance"] = self.__tolerance
        model_current_paramters["alpha"] = self.__alpha
        model_current_paramters["eta"] = self.__eta
        model_current_paramters["lamb"] = self.__lamb

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            fistawithelasticregressionmodel = FistaRegressionWithElastic(
                maxIter=self.__max_iter,
                tolerance=self.__tolerance,
                alpha = self.__alpha,
                eta=self.__eta,
                lamb=self.__lamb,
            )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "FistaWithElasticRegression"

        # 定义模型类别
        model_type = REGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = FistaWithElasticRegressionParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=fistawithelasticregressionmodel, model_name=model_name, model_type=model_type,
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

