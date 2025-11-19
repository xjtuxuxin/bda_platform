#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : RegressionEvaluation.py
# @Author: yuegd
# @Date  : 2019/7/12
# @Desc  : 回归评估指标，包括MAE、MSE、RMSE等指标

import math

from sklearn import metrics

from Utils.NpEncoder import *
from common.ConstVariables import *
from dataprocentity.EvaluationEntity import EvaluationEntity


# 多分类评估指标
class RegressionEvaluation:

    def __init__(self, parameter, data_frame_enitity_list):
        self.__data_frame_list = data_frame_enitity_list
        self.__original_score = parameter['original_score_name']
        self.__predict_score = parameter['predict_result_name']

    def algorithm_process(self):
        # 定义返回结果:o1端口返回预测的data_frame
        output_map = dict()
        try:
            result_list = []
            for df in self.__data_frame_list:
                evaluation = dict()
                value_data = dict()
                compare_data = dict()
                original_score_ = df.data_frame[self.__original_score]
                predict_score_ = df.data_frame[self.__predict_score]
                if original_score_ is None:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_01"
                    return output_map
                if predict_score_ is None:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_02"
                    return output_map
                value_data['MAE'] = metrics.mean_absolute_error(original_score_, predict_score_)
                value_data['MSE'] = metrics.mean_squared_error(original_score_, predict_score_)
                value_data['RMSE'] = np.sqrt(value_data['MSE'])
                try:
                    value_data['MSLE'] = metrics.mean_squared_log_error(original_score_, predict_score_)
                except:
                    print("Can not get MSLE value.")
                value_data['R2'] = metrics.r2_score(original_score_, predict_score_)
                value_data['EV'] = metrics.explained_variance_score(original_score_, predict_score_)
                evaluation['value_data'] = value_data

                labels = dict()
                labels['original_label'] = self.__original_score
                labels['predict_label'] = self.__predict_score
                evaluation['labels'] = labels

                # compare_data['x1'] = list(original_score_)
                # compare_data['x2'] = list(predict_score_)
                compare_data['x1'] = [round(i, 4) for i in original_score_]
                compare_data['x2'] = [round(i, 4) for i in predict_score_]
                compare_data['min_value'] = math.floor(min(min(list(predict_score_)), min(list(original_score_))))
                compare_data['max_value'] = math.ceil(max(max(list(predict_score_)), max(list(original_score_))))
                evaluation['compare_data'] = compare_data

                evaluation['compare_list1'] = [[k, v] for k, v in
                                               zip(compare_data['x1'], compare_data['x2'])]
                evaluation['compare_list2'] = [[k, v, k, v] for k, v in
                                               zip(compare_data['x1'], compare_data['x2'])]
                result_list.append(evaluation)

            evaluation_result = json.dumps(result_list, cls=NpEncoder)
            # print('Regression Evaluation: ', evaluation_result)
            output_map[OUTPUT_PORT_PREFIX + "01"] = EvaluationEntity(evaluation_result)
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
        except:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_08"
        return output_map
