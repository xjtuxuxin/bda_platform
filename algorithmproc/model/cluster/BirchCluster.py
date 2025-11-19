#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BirchCluster.py
# @Author: huan_liu
# @Date  : 2019/10/8
# @Desc  : BirchCluster 实现了Birch算法

from sklearn.cluster import Birch
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# BirchCluster聚类模型
class BirchClusterRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame

        self.__threshold = float(parameter["threshold"])
        self.__branching_factor = int(parameter["branching_factor"])
        self.__n_clusters = int(parameter["n_clusters"])

        if parameter["compute_labels"] == TRUE_INT or parameter["compute_labels"] == TRUE_STR:
            self.__compute_labels = True
        else:
            self.__compute_labels = False

        if parameter["copy"] == TRUE_INT or parameter["copy"] == TRUE_STR:
            self.__copy = True
        else:
            self.__copy = False


        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["threshold"] = self.__threshold
        model_current_paramters["branching_factor"] = self.__branching_factor
        model_current_paramters["n_clusters"] = self.__n_clusters
        model_current_paramters["compute_labels"] = self.__compute_labels
        model_current_paramters["copy"] = self.__copy

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        #设置算法
        try:
            model = Birch(threshold=self.__threshold, branching_factor=self.__branching_factor,
                           n_clusters=self.__n_clusters, compute_labels=self.__compute_labels,
                           copy=self.__copy
                           )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "BirchCluster"

        # 打印模型训练成功
        print("{} 模型训练成功, ".format(model_name))
        # print(model.fit_predict(train_X))

        # 定义模型类别
        model_type = CLUSTER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BirchClusterParamtersSpace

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
