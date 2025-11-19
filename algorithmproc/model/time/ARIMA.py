#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ARIMA.py
# @Author: linasun
# @Date  : 2020/6/8
# @Desc  : ARIMA求解时间序列模型

from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
import pandas as pd
import numpy as np
from statsmodels.tsa.arima_model import ARIMA
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt


class ARIMARequest:

    def __init__(self, parameter, ArrayEntity):

        self.__array_frame = ArrayEntity.array
        self.__other_param = ArrayEntity.other_param

        self.__p = int(parameter["p"])  # 自回归阶数
        self.__d = int(parameter["d"])  # 差分参数
        self.__q = int(parameter["q"])  # 移动平均项数
        self.__method = parameter["method"]  # 最大化似然函数方法
        self.__trend = parameter["Trend"]  # 是否包含常数项
        self.__solver = parameter["Solver"]  # 求解方法
        self.__maxiter = int(parameter["Maxiter"])  # 最大迭代次数
        # self.__tol = int(parameter["tol"])  # 收敛停止准则

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        # 当前模型参数值
        model_current_paramters = dict()
        model_current_paramters["p"] = self.__p
        model_current_paramters["d"] = self.__d
        model_current_paramters["q"] = self.__q
        model_current_paramters["method"] = self.__method
        model_current_paramters["trend"] = self.__trend
        model_current_paramters["solver"] = self.__solver
        model_current_paramters["maxiter"] = self.__maxiter
        # model_current_paramters["tol"] = self.__tol

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # # 划分训练集和测试集
        import numpy as np

        # 转换数据形式
        data0 = self.__array_frame
        A = np.transpose(data0[0].reshape(-1, 1))[0]
        y = np.transpose(data0[1].reshape(-1, 1))[0]
        train = A

        # 定义模型结构
        try:
            model = ARIMA(train, order=(self.__p, self.__d, self.__q))
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 模型训练
        model_fit = model.fit(method=self.__method, trend=self.__trend, solver=self.__solver, maxiter=self.__maxiter)
        arimamodel = Model(model_fit, self.__p, self.__d, self.__q)

        # 定义模型名称
        model_name = "ARIMA"

        # 定义模型类别
        model_type = AUTOREGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = ARIMAParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        out_model_entity = ModelEntity(model=arimamodel, model_name=model_name, model_type=model_type,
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


class Model:
    def __init__(self, model_fit, p, d, q):
        self.__model_fit = model_fit
        self.__p = p
        self.__d = d
        self.__q = q

    def model_fit(self):
        return self.__model_fit

    def p(self):
        return self.__p

    def d(self):
        return self.__d

    def q(self):
        return self.__q

    def predict(self, testdata):
        # 转换数据形式
        import numpy as np
        test_X = np.transpose(testdata[0].reshape(-1, 1))[0]
        test_Y = np.transpose(testdata[1].reshape(-1, 1))[0]
        # # 模型预测
        history = [x for x in test_X]
        predictions = list()
        for t in range(len(test_X)):
            model = ARIMA(history, order=(self.__p, self.__d, self.__q))
            model_fit = model.fit()
            output = model_fit.forecast()
            yhat = output[0]
            predictions.append(yhat)
            obs = test_X[t]  # 滚动预测
            history.append(obs)

        # 画出实际结果和预测的结果
        # plt.plot(predictions, 'r', label='prediction')
        # plt.plot(test_Y, 'b', label='real')
        # plt.legend(loc='best')
        # plt.show()
        return predictions


# 模型预测
class predict:
    def __init__(self, p, d, q):
        self.__p = p
        self.__d = d
        self.__q = q

    def fit(self, testdata):
        # 转换数据形式
        import numpy as np
        test_X = np.transpose(testdata[0].reshape(-1, 1))[0]
        test_Y = np.transpose(testdata[1].reshape(-1, 1))[0]
        # # 模型预测
        history = [x for x in test_X]
        predictions = list()
        for t in range(len(test_X)):
            model = ARIMA(history, order=(self.__p, self.__d, self.__q))
            model_fit = model.fit()
            output = model_fit.forecast()
            yhat = output[0]
            predictions.append(yhat)
            obs = test_X[t]  # 滚动预测
            history.append(obs)

        # 画出实际结果和预测的结果
        plt.plot(predictions, 'r', label='prediction')
        plt.plot(test_Y, 'b', label='real')
        plt.legend(loc='best')
        plt.show()
        return predict
