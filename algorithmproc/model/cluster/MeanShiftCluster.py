#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : MeanShiftCluster.py
# @Author: huan_liu
# @Date  : 2019/9/8
# @Desc  : MeanShiftCluster 实现了Mean Shift算法，又称均值漂移聚类

from sklearn.cluster import MeanShift, estimate_bandwidth
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *

# MeanShiftCluster聚类模型
class MeanShiftClusterRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame
        if float(parameter["bandwidth"]) < ZERO:
            self.__bandwidth = None
        else:
            self.__bandwidth = float(parameter["bandwidth"])
        if parameter["seeds"] < ZERO:
            self.__seeds = None
        else:
            self.__seeds = parameter["seeds"]
        if parameter["bin_seeding"] == TRUE_INT or parameter["bin_seeding"] == TRUE_STR:
            self.__bin_seeding = True
        else:
            self.__bin_seeding = False

        self.__min_bin_freq = int(parameter["min_bin_freq"])

        if parameter["cluster_all"] == TRUE_INT or parameter["cluster_all"] == TRUE_STR:
            self.__cluster_all = True
        else:
            self.__cluster_all = False

        self.__n_jobs = int(parameter["n_jobs"])

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["bandwidth"] = self.__bandwidth
        model_current_paramters["seeds"] = self.__seeds
        model_current_paramters["min_bin_freq"] = self.__min_bin_freq
        model_current_paramters["cluster_all"] = self.__cluster_all
        model_current_paramters["n_jobs"] = self.__n_jobs

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            model = MeanShift(bandwidth=self.__bandwidth, seeds=self.__seeds, bin_seeding=self.__bin_seeding,
                              min_bin_freq=self.__min_bin_freq, cluster_all=self.__cluster_all, n_jobs=self.__n_jobs
                                  )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map


        # 定义模型名称
        model_name = "MeanShiftCluster"

        # 打印模型训练成功
        print("{} 模型训练成功".format(model_name))

        # 定义模型类别
        model_type = CLUSTER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = MeanShiftClusterParamtersSpace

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
