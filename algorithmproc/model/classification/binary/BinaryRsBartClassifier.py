#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryRsBartClassifier.py
# @Author: linasun
# @Date  : 2020/8/5
# @Desc  : 二分类RS_Bart
# @Desc  : Guan-Wei W , Chun-Xia Z , Qing-Yan Y . RS-BART: a Novel Technique to Boost the Prediction Ability of Bayesian
# @Desc  : Additive Regression Trees[J]. Chinese Journal of Engineering Mathematics, 2019.


from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
import numpy as np
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
import rpy2
import rpy2.robjects as robjects
from rpy2.robjects import pandas2ri
import os
from sklearn.metrics import mean_squared_error
from math import sqrt

# 二分类XGBoost模型
class BinaryRsBartClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__B = int(parameter["B"])  # Execute Times
        self.__r = float(parameter["r"]) # 变量比例
        self.__numtree = int(parameter["numtree"])  # 树的个数
        self.__numburn = int(parameter["numburn"])  # MCMC采样数
        self.__numiterafterburn = int(parameter["numiterafterburn"])  #从后验分布中的采样数
        self.__alpha = float(parameter["alpha"])
        self.__beta = float(parameter["beta"])
        self.__k = float(parameter["k"])
        self.__q = float(parameter["q"])
        self.__nu = float(parameter["nu"])

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param
        self.__featuresCol = data_frame_enitity.other_param.features_col
        self.__labelCol = data_frame_enitity.other_param.label_col

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["B"] = self.__B
        model_current_paramters["r"] = self.__r
        model_current_paramters["numtree"] = self.__numtree
        model_current_paramters["numburn"] = self.__numburn
        model_current_paramters["numiterafterburn"] = self.__numiterafterburn
        model_current_paramters["alpha"] = self.__alpha
        model_current_paramters["beta"] = self.__beta
        model_current_paramters["k"] = self.__k
        model_current_paramters["q"] = self.__q
        model_current_paramters["nu"] = self.__nu

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 模型训练
        os.environ['R_USER'] = os.path.abspath(os.path.join(rpy2.__file__, ".."))
        train_y = self.__data_frame[self.__labelCol]  # 训练集标签
        train_X = self.__data_frame[self.__featuresCol]  # 训练集特征矩阵

        # 定位到工程的根目录
        base_path = os.path.abspath(os.path.dirname(os.path.realpath(
            __file__)) + os.path.sep + ".." + os.path.sep + ".." + os.path.sep + ".." + os.path.sep + "..")
        robjects.r.source(base_path + '/algorithmlibs/modellib/RS_BART.R')
        values_X = train_X
        values_y = train_y.values
        pandas2ri.activate()
        result =robjects.r.add(values_X, values_y, self.__r, self.__numtree, self.__numburn, self.__numiterafterburn,
                               self.__alpha, self.__beta, self.__k, self.__q, self.__nu, self.__B)
        print("Train Model is successful")

        ## 模型预测
        def predict(model,B,test_X):
            # 定位到工程的根目录
            base_path = os.path.abspath(os.path.dirname(os.path.realpath(
                __file__)) + os.path.sep + ".." + os.path.sep + ".." + os.path.sep + ".." + os.path.sep + "..")
            robjects.r.source(base_path + '/algorithmlibs/modellib/predict.R')
            values_X = test_X
            # values_y = test_y.values
            modelist = model[0]
            ind = model[1]
            pandas2ri.activate()
            a = robjects.r.predict(modelist, ind, values_X,  B)
            predict_label = np.asarray(a)
            values_y[values_y != 1] = 0
            # rms = sqrt(mean_squared_error(predict_label, values_y))
            return predict_label

        # 定义模型名称
        model_name = "BinaryRsBartClassifier"

        # 定义模型类别
        model_type = BINARY_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BinaryRsBartClassifierParamtersSpace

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
                                         model_feature_col = self.__featuresCol,
                                         model_label_col = self.__labelCol
                                        )
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                            self.__other_param)

        # 判断返回的模型是否是None
        if out_model_entity.model == None:

            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_10"
            return output_map

        # out_model_entity = ModelTrainRequest(input_model_entity, input_data_entity).algorithm_process()

        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
