#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : WFCCluster.py
# @Author: huan_liu
# @Date  : 2020/7/8
# @Desc  : WFCCluster 实现了Weber-Fechner Clustering

from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
import os
import numpy as np
import pandas as pd
import algorithmlibs.modellib.wfc.clustering_executor as ce
import math

# WFCCluster聚类模型
class WFCClusterRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame

        self.__lambda = float(parameter["lambda"]) # Weber-Fechner系数
        self.__startScale = int(parameter["startScale"]) # 编码开始尺度
        self.__endScale = int(parameter["endScale"]) # 编码结束尺度
        self.__codeModel = parameter["codeModel"] # 模型编码方式

        standard = parameter["standardization"] # 是否标准化

        self.__standardization = True # 是否标准化
        if standard == "0":
            self.__standardization = False

        self.__numHashTables = int(parameter["numHashTables"])  # 哈希表对象数
        self.__numBuckets = int(parameter["numBuckets"])  # 哈希表子群数
        self.__outputPath = parameter["outputPath"]  # 输出路径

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
        model_current_paramters["lambda"] = self.__lambda
        model_current_paramters["startScale"] = self.__startScale
        model_current_paramters["endScale"] = self.__endScale
        model_current_paramters["codeModel"] = self.__codeModel
        model_current_paramters["standardization"] = self.__standardization
        model_current_paramters["numHashTables"] = self.__numHashTables
        model_current_paramters["numBuckets"] = self.__numBuckets
        model_current_paramters["outputPath"] = self.__outputPath

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 训练集
        try:
            train_X = self.__data_frame[self.__featuresCol].values  # 训练集特征矩阵
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_01"
            return output_map

        # 设置模型参数并训练
        try:
            # Initialize the clustering instance.
            cluster = ce.executor(train_X, self.__lambda)
            # Encode all input data.
            cluster.encoding()
            # Clustering at each scale s.
            print("最大尺度为：{}".format(cluster.scale_num))
            for s in range(0, cluster.scale_num):
                # for s in range(0, cluster.scale_num):
                print("当前尺度为{}，总尺度为{}".format(s,cluster.scale_num))
                ##Compute all codes at current scale s.
                cur_code_set = cluster.currentcodes(s)
                ##Operations for each code c.
                for c in cur_code_set:
                    ###Compute neighbor set of c.
                    nbr_c_set = cluster.neighbors(c, cur_code_set)
                    ###Establish connections in c's neighbor set.
                    cluster.connection(c, nbr_c_set)
                ##Compute the clustering result at scale s.
                cluster.scale_rs(s)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
            return output_map

        # # 生成各个尺度上的分类结果
        # results = cluster.all_rs()
        # resultsdic = {}
        # for i, rs in enumerate(results):
        #     # np.savetxt(r"D:\worktemp\clustering-python\originaldata\%d.txt"%(i), rs)
        #     resultsdic["scale_{}".format(i)] = rs[0].astype(np.int64)
        #
        # resultspd = pd.DataFrame(resultsdic)  # 将字典转换成为数据框

        # 定义模型名称
        model_name = "WFCCluster"

        # 打印模型训练成功
        print("{} 模型训练成功, ".format(model_name))
        # print(model.fit_predict(train_X))

        # 定义模型类别
        model_type = CLUSTER


        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = WFCClusterParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称

        model_predict_label_method = PREDICT_NULL

        # 回归没有输出每一类label的概率的功能
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=cluster, model_name=model_name, model_type=model_type,
                                         model_predict_label_method=model_predict_label_method,
                                         model_predict_proba_method=model_predict_proba_method,
                                         model_fit_params=fit_params,
                                         model_paramters_space=model_parameters_json,
                                         model_current_paramters=model_current_paramters_json)
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                            self.__other_param)

        out_model_entity = ModelTrainRequest(input_model_entity, input_data_entity).algorithm_process()

        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
