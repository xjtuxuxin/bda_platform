#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : GeneralizedLinearRegression.py
# @Author: huan_liu
# @Date  : 2019/7/26
# @Desc  : 融合了linear，lasso，ridge，elasticnet的线性方法

from sklearn.linear_model import ElasticNet, LinearRegression, Lasso, Ridge
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# GeneralizedLinearRegression
class GeneralizedLinearRegressionRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame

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
        self.__max_iter = int(parameter["max_iter"])  # 迭代次数
        self.__model_type = parameter["model_type"]

        # 根据不同的模型类型设置对应的参数
        if self.__model_type == "Lasso":
            self.__alpha = float(parameter["lasso_l1"])  # L1项系数
        elif self.__model_type == "Ridge":
            self.__alpha = float(parameter["ridge_l2"])  # L2项系数
            # self.__solver = parameter["solver"]  # 在计算例程中使用的解算器
        elif self.__model_type == "ElasticNet":
            # L1和L2系数
            if float(parameter["elasticnet_l1"]) == 0.0 and float(parameter["elasticnet_l2"]) == 0.0:  # 同时为0则相当于线性普通最小二乘法
                self.__alpha = 0.0
                self.__l1_ratio = 0.0
            else:
                self.__alpha = float(parameter["elasticnet_l1"]) + float(parameter["elasticnet_l2"])
                self.__l1_ratio = float(parameter["elasticnet_l1"]) / (float(parameter["elasticnet_l1"]) + float(parameter["elasticnet_l2"]))
        else:
            pass


        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["fit_intercept"] = self.__fit_intercept
        model_current_paramters["normalize"] = self.__normalize
        model_current_paramters["max_iter"] = self.__max_iter
        model_current_paramters["model_type"] = self.__model_type

        if self.__model_type == "Lasso":
            model_current_paramters["alpha"] = self.__alpha
        elif self.__model_type == "Ridge":
            model_current_paramters["alpha"] = self.__alpha
            # model_current_paramters["solver"] = self.__solver

        elif self.__model_type == "ElasticNet":
            model_current_paramters["alpha"] = self.__alpha
            model_current_paramters["l1_ratio"] = self.__l1_ratio

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        if self.__model_type == "Lasso":
            # 设置模型参数
            try:
                model = Lasso(
                    fit_intercept=self.__fit_intercept,
                    normalize=self.__normalize,
                    alpha=self.__alpha,
                    max_iter=self.__max_iter
                )
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

        elif self.__model_type == "Ridge":
            # 设置模型参数
            try:
                model = Ridge(
                    fit_intercept=self.__fit_intercept,
                    normalize=self.__normalize,
                    alpha=self.__alpha,
                    max_iter=self.__max_iter,
                    # solver=self.__solver
                )
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map
        elif self.__model_type == "ElasticNet":
            # 设置模型参数
            try:
                model = ElasticNet(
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

        else:
            # 设置模型参数
            try:
                model = LinearRegression(
                    fit_intercept=self.__fit_intercept,
                    normalize=self.__normalize
                )
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

        # 定义模型名称
        model_name = "GeneralizedLinearRegression"

        # 定义模型类别
        model_type = REGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = GeneralizedLinearRegressionParamtersSpace[self.__model_type]

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT


        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=model, model_name=model_name, model_type=model_type,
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
