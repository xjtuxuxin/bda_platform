#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : MiniBatchKMeansCluster.py
# @Author: huan_liu
# @Date  : 2019/7/19
# @Desc  : MiniBatchKMeansCluster聚类算法，包含KMeans++，只支持连续变量

from sklearn.cluster import MiniBatchKMeans
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# MiniBatchKMeans聚类模型
class MiniBatchKMeansClusterRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame
        self.__n_clusters = int(parameter["n_clusters"])  # 要形成的团簇数目以及要生成的质心数。
        self.__init = parameter["init"]  # 初始化方法，默认k-means++
        self.__max_iter = int(parameter["max_iter"])
        self.__batch_size = int(parameter["batch_size"])  # batch大小
        self.__n_init = int(parameter["n_init"])

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param
        self.__cat_features = data_frame_enitity.other_param.cat_features_col
        self.__featuresCol = data_frame_enitity.other_param.features_col
        self.__labelCol = data_frame_enitity.other_param.label_col
        self.__data_k_flod = data_frame_enitity.other_param.data_k_flod
        self.__data_k_flod_score = data_frame_enitity.other_param.data_k_flod_score

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["n_clusters"] = self.__n_clusters
        model_current_paramters["n_init"] = self.__n_init
        model_current_paramters["max_iter"] = self.__max_iter
        # model_current_paramters["model_type"] = self.__model_type

        model_current_paramters["init"] = self.__init
        model_current_paramters["batch_size"] = self.__batch_size


        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 训练集
        try:
            train_X = self.__data_frame[self.__featuresCol]  # 训练集特征矩阵
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_01"
            return output_map

        # 设置模型参数
        try:
            mini_batch_kmeans_model = MiniBatchKMeans(n_clusters=self.__n_clusters, init=self.__init,
                                                      n_init=self.__n_init,
                                                      max_iter=self.__max_iter, batch_size=self.__batch_size, verbose=1
                                                      )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 训练模型
        try:
            mini_batch_kmeans_model.fit(train_X)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
            return output_map

        # 定义模型名称
        model_name = "MiniBatchKMeansCluster"

        # 打印模型训练成功
        print("{}模型训练成功, 其中样本距离最近的聚类中心的总和是{}".format(model_name, mini_batch_kmeans_model.inertia_))

        # 定义模型类别
        model_type = CLUSTER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters =MiniBatchKMeansClusterParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        out_model_entity = ModelEntity(
            model=mini_batch_kmeans_model,
            model_name=model_name,
            model_type=model_type,
            model_feature_col=self.__featuresCol,
            model_label_col=self.__labelCol,
            model_predict_label_method=model_predict_label_method,
            model_predict_proba_method=model_predict_proba_method,
            model_fit_params=fit_params,
            model_data_frame=self.__data_frame,
            model_k_flod=self.__data_k_flod,
            model_k_flod_score=self.__data_k_flod_score,
            model_paramters_space=model_parameters_json,
            model_current_paramters=model_current_paramters_json,
            model_categroy_col=self.__cat_features
        )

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