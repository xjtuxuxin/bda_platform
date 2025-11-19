#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : MogLinearRegression.py
# @Author: linasun
# @Date  : 2020/9/9
# @Desc  : 线性回归Mog
# @Desc  :

from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
import numpy as np
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
from sklearn.metrics import mean_squared_error
from math import sqrt
from algorithmlibs.modellib.Mog.cvmogspreg import *


# 线性回归MogLinearRegression模型
class MogLinearRegressionRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__k = int(parameter["k"])  # 高斯分布个数
        self.__nlambda = int(parameter["nlambda"])  # 正则化参数个数
        self.__nfold = int(parameter["nfold"])  # 交叉验证
        self.__maxIter = int(parameter["maxIter"])  # 迭代次数
        self.__tol = float(parameter["tol"])  # 收敛阈值
        self.__rho = float(parameter["rho"])  # 罚参数
        self.__key = parameter["key"]  # 准则选择

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param
        self.__featuresCol = data_frame_enitity.other_param.features_col
        self.__labelCol = data_frame_enitity.other_param.label_col

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["k"] = self.__k
        model_current_paramters["nlambda"] = self.__nlambda
        model_current_paramters["nfold"] = self.__nfold
        model_current_paramters["maxIter"] = self.__maxIter
        model_current_paramters["tol"] = self.__tol
        model_current_paramters["rho"] = self.__rho
        model_current_paramters["key"] = self.__key

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 模型训练
        train_y = self.__data_frame[self.__labelCol]  # 训练集标签
        train_X = self.__data_frame[self.__featuresCol]  # 训练集特征矩阵
        values_X = train_X
        values_y = np.transpose(train_y.values)[0]
        BETA, W, meanBIC, meanRSS, lamb = cvmogspreg(values_X, values_y).fit(self.__k, self.__nlambda, self.__nfold,
                                                                             self.__maxIter, self.__tol, self.__rho)
        if self.__key == 'RSS':
            beta_index = np.argmin(meanRSS)
            b2 = BETA[:, beta_index]
        if self.__key == 'BIC':
            beta_index = np.argmin(meanBIC)
            b2 = BETA[:, beta_index]
        # beta_index = np.argmin(meanRSS)
        # b2 = BETA[:, beta_index]
        # predict = np.dot(values_X, b2)
        # error1 = mean_squared_error(values_y, predict)
        #
        # print("error1 ", error1)

        result = b2

        # 定义模型名称
        model_name = "MogLinearRegression"

        # 定义模型类别
        model_type = REGRESSION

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
