#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : GMMCluster.py
# @Author: huan_liu
# @Date  : 2019/9/19
# @Desc  : GMMCluster 实现了混合高斯聚类

from sklearn.mixture import GaussianMixture
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# GMMCluster聚类模型
class GMMClusterRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame
        self.__n_components = int(parameter["n_components"])
        self.__covariance_type = parameter["covariance_type"]
        self.__max_iter = int(parameter["max_iter"])
        self.__tol = float(parameter["tol"])
        self.__init_params = parameter["init_params"]
        self.__random_state = int(parameter["random_state"])

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["n_components"] = self.__n_components
        model_current_paramters["covariance_type"] = self.__covariance_type
        model_current_paramters["max_iter"] = self.__max_iter
        model_current_paramters["tol"] = self.__tol
        model_current_paramters["init_params"] = self.__init_params
        model_current_paramters["random_state"] = self.__random_state

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)


        try:
            model = GaussianMixture(**model_current_paramters)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "GMMCluster"

        # print(model.fit_predict(train_X))

        # 定义模型类别
        model_type = CLUSTER


        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = GMMClusterParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称

        model_predict_label_method = PREDICT

        # 回归没有输出每一类label的概率的功能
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
