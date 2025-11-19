#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : FuzzyCMeansCluster.py
# @Author: huan_liu
# @Date  : 2019/7/22
# @Desc  : FuzzyCMeans聚类算法

from skcmeans.algorithms import Probabilistic, GustafsonKesselMixin
from skcmeans.initialization import initialize_random, initialize_probabilistic
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *

# 定义 FuzzyCMeans的类，支持椭球形数据
class FuzzyCMeans(Probabilistic, GustafsonKesselMixin):
    pass


#  FuzzyCMeans聚类模型
class FuzzyCMeansClusterRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame
        self.__n_clusters = int(parameter["n_clusters"])  # 要形成的团簇数目以及要生成的质心数。
        self.__n_init = int(parameter["n_init"])
        self.__max_iter = int(parameter["max_iter"])
        self.__metric = parameter["metric"]  # 距离度量方式，默认欧氏距离 'euclidean',可选择余弦度量'cityblock'
        self.__m = float(parameter["m"])  # 模糊参数, 该参数越大，从完全隶属到零隶属度的下降速率越低。

        if parameter["initialization"] == 'random':  # 初始化方式，initialize_random, initialize_probabilistic两种
            self.__initialization = initialize_random

        else:
            self.__initialization = initialize_probabilistic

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
        model_current_paramters["initialization"] = self.__initialization.__name__
        model_current_paramters["metric"] = self.__metric
        model_current_paramters["m"] = self.__m

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 训练集
        try:
            train_X = self.__data_frame[self.__featuresCol].values  # 训练集特征矩阵
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_01"
            return output_map

        # 设置模型参数
        try:
            fuzzycmeans_model = FuzzyCMeans(n_clusters=self.__n_clusters, n_init=self.__n_init,
                                            max_iter=self.__max_iter, metric=self.__metric, m=2,
                                            initialization=self.__initialization, verbose=1
                                            )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 训练模型
        try:
            fuzzycmeans_model.fit(train_X)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
            return output_map

        # 定义模型名称
        model_name = "FuzzyCMeansCluster"

        # 打印模型训练成功
        print("{}模型训练成功, 其中模型是{}".format(model_name, fuzzycmeans_model))

        print("{}个聚类中心分别为{}".format(self.__n_clusters, fuzzycmeans_model.calculate_centers(train_X)))

        print("每个样本概率属于各个中心的概率为\n{}".format(fuzzycmeans_model.calculate_memberships(train_X)))

        # 定义模型类别
        model_type = CLUSTER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = FuzzyCMeansClusterParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        out_model_entity = ModelEntity(
            model=fuzzycmeans_model,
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
