#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryClassifierEvaluation.py
# @Author: yuegd
# @Date  : 2019/7/2
# @Desc  : 二分类评估指标，包括混淆矩阵、F1、ROC等

from sklearn import metrics

from Utils.NpEncoder import *
from common.ConstVariables import *
from dataprocentity.EvaluationEntity import EvaluationEntity


# 二分类评估指标
class BinaryClassifierEvaluation:

    def __init__(self, parameter, data_frame_enitity_list):
        self.__data_frame_list = data_frame_enitity_list
        self.__original_label = parameter['original_label_name']
        self.__predict_label = parameter['predict_result_name']
        self.__predict_proba = parameter['predict_proba_name']
        self.__positive_label_value = parameter['positive_label_value']

    def algorithm_process(self):
        output_map = dict()
        try:
            result_list = []
            for df in self.__data_frame_list:
                evaluation = dict()
                value_data = dict()
                original_label_ = df.data_frame[[self.__original_label]]
                predict_label_ = df.data_frame[[self.__predict_label]]

                if original_label_ is None:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_01"
                    return output_map
                if predict_label_ is None:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_02"
                    return output_map
                value_data['Accuracy'] = metrics.accuracy_score(original_label_, predict_label_)
                value_data['AUC'] = metrics.roc_auc_score(original_label_, predict_label_)
                value_data['MCC'] = metrics.matthews_corrcoef(original_label_, predict_label_)
                try:
                    value_data['Precision'] = metrics.precision_score(original_label_, predict_label_)
                except:
                    value_data['Precision'] = metrics.precision_score(original_label_, predict_label_, average='micro')
                try:
                    value_data['Recall'] = metrics.recall_score(original_label_, predict_label_)
                except:
                    value_data['Recall'] = metrics.recall_score(original_label_, predict_label_, average='micro')
                try:
                    value_data['F1 Score'] = metrics.f1_score(original_label_, predict_label_)
                except:
                    value_data['F1 Score'] = metrics.f1_score(original_label_, predict_label_, average='micro')

                labels = sorted(list(set(original_label_[self.__original_label])))
                evaluation['labels'] = labels
                confusion_matrix = metrics.confusion_matrix(original_label_, predict_label_, labels=labels)
                matrix_v = []
                tmp_max = confusion_matrix[0][0]
                tmp_min = confusion_matrix[0][0]
                tmp_total = 0
                for i in range(len(labels)):
                    for j in range(len(labels)):
                        matrix_v.append([i, len(labels) - 1 - j, confusion_matrix[len(labels) - 1 - j][i]])
                        tmp_total += confusion_matrix[i][j]
                        if confusion_matrix[i][j] < tmp_min:
                            tmp_min = confusion_matrix[i][j]
                        if confusion_matrix[i][j] > tmp_max:
                            tmp_max = confusion_matrix[i][j]
                matrix_value = dict()
                matrix_value['value_matrix'] = matrix_v
                matrix_value['value_min'] = tmp_min
                matrix_value['value_max'] = tmp_max
                matrix_value['value_total'] = tmp_total
                evaluation['matrix_value'] = matrix_value

                if self.__predict_proba is None or len(self.__predict_proba) == 0:
                    print("DataFrame has no specified predict_proba column!")
                elif self.__predict_proba + '_' + str(self.__positive_label_value) not in df.data_frame.columns.values:
                    print("DataFrame has predict_proba but no specified positive label column!")
                else:
                    predict_proba_ = df.data_frame[[self.__predict_proba + '_' + str(self.__positive_label_value)]]
                    value_data['Log Loss'] = metrics.log_loss(original_label_, predict_proba_)
                    value_data['Average Precision'] = metrics.average_precision_score(original_label_, predict_proba_)

                    if str(original_label_.dtypes[0]).startswith("int"):
                        pos_label = int(self.__positive_label_value)
                    else:
                        # print(str(original_label_.dtypes[0]))
                        output_map[ALGORITHM_EXECUTE_RESULT] = 0
                        output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_04"
                        return output_map
                    metric_roc = metrics.roc_curve(original_label_, predict_proba_, pos_label=pos_label)
                    metric_prc = metrics.precision_recall_curve(original_label_, predict_proba_, pos_label=pos_label)

                    line_data_list = []
                    line_data = dict()
                    line_data['class'] = str(self.__positive_label_value)
                    line_data['AUC'] = value_data['AUC']
                    line_data['roc_value'] = [[k, v] for k, v in zip(metric_roc[0], metric_roc[1])]
                    line_data['prc_value'] = [[k, v] for k, v in zip(metric_prc[0], metric_prc[1])]
                    eval_length = len(metric_roc[0])
                    if eval_length >= 1000:
                        line_data['roc_value'] = line_data['roc_value'][::int(eval_length / 500)]
                    eval_length = len(metric_prc[0])
                    if eval_length >= 1000:
                        line_data['prc_value'] = line_data['prc_value'][::int(eval_length / 500)]
                    line_data_list.append(line_data)
                    evaluation['line_data'] = line_data_list
                evaluation['value_data'] = value_data
                result_list.append(evaluation)

            # 定义返回结果:o1端口返回预测的data_frame
            evaluation_result = json.dumps(result_list, cls=NpEncoder)
            # print('Binary Classifier Evaluation: ', evaluation_result)
            output_map[OUTPUT_PORT_PREFIX + "01"] = EvaluationEntity(evaluation_result)
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
            return output_map
        except:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_08"  # 不支持的模型
            return output_map
