#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ClusterEvaluation.py
# @Author: yuegd
# @Date  : 2019/10/12
# @Desc  : 聚类评估指标

from sklearn import metrics

from Utils.NpEncoder import *
from common.ConstVariables import *
from dataprocentity.EvaluationEntity import EvaluationEntity


# 多分类评估指标
class ClusterEvaluation:

    def __init__(self, parameter, data_frame_enitity_list):
        self.__data_frame_list = data_frame_enitity_list
        # self.__original_score = parameter['original_score_name']
        self.__predict_score = parameter['predict_score_name']

    def algorithm_process(self):
        # 定义返回结果:o1端口返回预测的data_frame
        output_map = dict()
        try:
            result_list = []
            for df in self.__data_frame_list:
                evaluation = dict()
                value_data = dict()
                cluster_data = dict()
                predict_score_ = df.data_frame[self.__predict_score]
                feature_df = df.data_frame.drop(columns=[self.__predict_score])
                if predict_score_ is None:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_01"
                    return output_map
                if len(set(list(predict_score_))) <= 1:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "07_00_02"
                    return output_map

                value_data['Silhouette'] = metrics.silhouette_score(feature_df, predict_score_,
                                                                          metric='euclidean')
                value_data['Calinski Harabasz'] = metrics.calinski_harabasz_score(feature_df, predict_score_)
                value_data['Davies Bouldin'] = metrics.davies_bouldin_score(feature_df, predict_score_)

                evaluation['value_data'] = value_data

                index_values = list(predict_score_.value_counts().index.values)
                index_cluster = list(predict_score_.value_counts())
                cluster_count = []
                cluster_list = []

                for i in range(len(index_cluster)):
                    cluster_count_data = dict()
                    cluster_count_data['value'] = index_cluster[i]
                    cluster_count_data['name'] = str(index_values[i])
                    cluster_list.append(cluster_count_data)
                    cluster_count.append(str(index_values[i]))
                evaluation['cluster_list'] = cluster_list
                evaluation['cluster_count'] = cluster_count
                result_list.append(evaluation)

            evaluation_result = json.dumps(result_list, cls=NpEncoder)
            # print('Cluster Evaluation: ', evaluation_result)
            output_map[OUTPUT_PORT_PREFIX + "01"] = EvaluationEntity(evaluation_result)
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
        except:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "07_00_01"
        return output_map
