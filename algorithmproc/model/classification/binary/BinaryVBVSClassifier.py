#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryVBVSClassifier.py
# @Author: linasun
# @Date  : 2020/8/31
# @Desc  : 二分类VBVS
# @Desc  : C. Zhang, S. Xu and J. Zhang. A Novel Variational Bayesian Method for Variable Selection in Logistic Regression Models. 2018

from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
import numpy as np
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
from algorithmlibs.modellib.VBVS.vbvs_logit import *

from sklearn.metrics import mean_squared_error
from math import sqrt


# 二分类VBVS模型
class BinaryVBVSClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__nrho = int(parameter["nrho"])  # rho的个数
        self.__rhomin = float(parameter["rhomin"])  # rho的最小值
        self.__rhomax = float(parameter["rhomax"])  # rho的最大值
        self.__optimal = parameter["optimal"]  # 准则选择
        self.__maxiter = int(parameter["maxiter"])  # 迭代次数
        self.__tol = float(parameter["tol"])  # 收敛阈值
        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param
        self.__featuresCol = data_frame_enitity.other_param.features_col
        self.__labelCol = data_frame_enitity.other_param.label_col

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["nrho"] = self.__nrho
        model_current_paramters["rhomin"] = self.__rhomin
        model_current_paramters["rhomax"] = self.__rhomax
        model_current_paramters["optimal"] = self.__optimal
        model_current_paramters["maxiter"] = self.__maxiter
        model_current_paramters["tol"] = self.__tol

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 模型训练
        train_y = self.__data_frame[self.__labelCol]  # 训练集标签
        train_X = self.__data_frame[self.__featuresCol]  # 训练集特征矩阵
        values_X = train_X
        values_y = train_y.values
        values_y[values_y != 1] = -1
        result = vbvs_logit(values_X, values_y).vbvs_logit(self.__nrho, self.__rhomin, self.__rhomax, self.__optimal,
                                                           self.__maxiter, self.__tol)

        # 定义模型名称
        model_name = "BinaryVBVSClassifier"

        # 定义模型类别
        model_type = BINARY_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BinaryVBVSClassifierParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label

        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回
        out_model_entity = ModelEntity(model=result, model_name=model_name, model_type=model_type,
                                       model_predict_label_method=model_predict_label_method,
                                       model_predict_proba_method=model_predict_proba_method,
                                       model_fit_params=fit_params,
                                       model_paramters_space=model_parameters,
                                       model_current_paramters=model_current_paramters,
                                       model_feature_col=self.__featuresCol,
                                       model_label_col=self.__labelCol
                                       )
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                            self.__other_param)

        # out_model_entity = ModelTrainRequest(input_model_entity, input_data_entity).algorithm_process()

        # 判断返回的模型是否是None
        if out_model_entity.model == None:

            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_10"
            return output_map

        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
