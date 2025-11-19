#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ElasticNetRegression.py
# @Author: huan_liu
# @Date  : 2019/7/24
# @Desc  : ElasticNetRegression ,L1+L2

from sklearn.linear_model import ElasticNet
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *



# ElasticNetRegression
class ElasticNetRegressionRequest:

    def __init__(self, parameter, data_frame_enitity):

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

        # 是否使用截距，默认True
        if parameter["fit_intercept"] == FALSE_STR or parameter["fit_intercept"] == FALSE_INT:
            self.__fit_intercept = False
        else:
            self.__fit_intercept = True
        # 是否要归一化，默认False
        if parameter["normalize"] == TRUE_STR or parameter["normalize"] == TRUE_INT:
            self.__normalize = True
        else:
            self.__normalize = False
        # L1和L2系数
        if float(parameter["elasticnet_l1"]) == 0.0 and float(parameter["elasticnet_l2"]) == 0.0:  # 同时为0则相当于线性普通最小二乘法
            self.__alpha = 0.0
            self.__l1_ratio = 0.0
        else:
            self.__alpha = float(parameter["elasticnet_l1"]) + float(parameter["elasticnet_l2"])
            self.__l1_ratio = float(parameter["elasticnet_l1"]) / (float(parameter["elasticnet_l1"]) + float(parameter["elasticnet_l2"]))
        self.__max_iter = int(parameter["max_iter"])  # 迭代次数

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["fit_intercept"] = self.__fit_intercept
        model_current_paramters["normalize"] = self.__normalize
        model_current_paramters["max_iter"] = self.__max_iter

        model_current_paramters["alpha"] = self.__alpha
        model_current_paramters["l1_ratio"] = self.__l1_ratio

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            elasticnetmodel = ElasticNet(
                fit_intercept=self.__fit_intercept,
                normalize=self.__normalize,
                alpha=self.__alpha,
                l1_ratio=self.__l1_ratio,
                max_iter=self.__max_iter,
            )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "ElasticNetRegression"

        # 定义模型类别
        model_type = REGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = ElasticNetRegressionParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=elasticnetmodel, model_name=model_name, model_type=model_type,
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
