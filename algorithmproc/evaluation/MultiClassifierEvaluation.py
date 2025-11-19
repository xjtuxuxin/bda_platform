#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : MultiClassifierEvaluation.py
# @Author: yuegd
# @Date  : 2019/7/5
# @Desc  : 多分类评估指标，包括混淆矩阵、宏平均F1等

from sklearn import metrics
from sklearn import preprocessing

from Utils.NpEncoder import *
from common.ConstVariables import *
from dataprocentity.EvaluationEntity import EvaluationEntity


# 多分类评估指标
class MultiClassifierEvaluation:

    def __init__(self, parameter, data_frame_enitity_list):
        self.__data_frame_list = data_frame_enitity_list
        self.__original_label = parameter['original_label_name']
        self.__predict_label = parameter['predict_result_name']
        self.__predict_proba = parameter['predict_proba_name']

    def algorithm_process(self):
        # 定义返回结果:o1端口返回预测的data_frame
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
                value_data['Cohen Kappa'] = metrics.cohen_kappa_score(original_label_, predict_label_)
                value_data['Hamming Loss'] = metrics.hamming_loss(original_label_, predict_label_)
                value_data['MCC'] = metrics.matthews_corrcoef(original_label_, predict_label_)
                value_data['Macro F1'] = metrics.f1_score(original_label_, predict_label_, average='macro')
                value_data['Micro F1'] = metrics.f1_score(original_label_, predict_label_, average='micro')
                # value_data['Macro Precision'] = metrics.precision_score(original_label_, predict_label_, average='macro')
                # value_data['Micro Precision'] = metrics.precision_score(original_label_, predict_label_, average='micro')
                # value_data['Macro Recall'] = metrics.recall_score(original_label_, predict_label_, average='macro')
                # value_data['Micro Recall'] = metrics.recall_score(original_label_, predict_label_, average='micro')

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
                elif self.__predict_proba + '_' + str(labels[0]) not in df.data_frame.columns.values:
                    print("DataFrame has predict_proba but no specified positive label column!")
                else:
                    # ROC曲线
                    line_data_list = []
                    one_hot_labels = preprocessing.label_binarize(original_label_, classes=labels)
                    for i in range(len(labels)):
                        fpr, tpr, _ = metrics.roc_curve(one_hot_labels[:, i],
                                                        df.data_frame[
                                                            self.__predict_proba + '_' + str(labels[i])])
                        roc_auc = metrics.auc(fpr, tpr)
                        precision, recall, _ = metrics.precision_recall_curve(one_hot_labels[:, i],
                                                                              df.data_frame[
                                                                                  self.__predict_proba + '_' + str(
                                                                                      labels[i])])
                        line_data = dict()
                        line_data['roc_value'] = [[k, v] for k, v in zip(fpr, tpr)]
                        line_data['prc_value'] = [[k, v] for k, v in zip(precision, recall)]
                        line_data['class'] = str(labels[i])
                        line_data['AUC'] = roc_auc
                        eval_length = len(fpr)
                        if eval_length >= 1000:
                            line_data['roc_value'] = line_data['roc_value'][::int(eval_length / 500)]
                        eval_length = len(precision)
                        if eval_length >= 1000:
                            line_data['prc_value'] = line_data['prc_value'][::int(eval_length / 500)]
                        line_data_list.append(line_data)
                    evaluation['line_data'] = line_data_list

                    predict_probas = []
                    for f in df.data_frame.columns.values:
                        if f.startswith(self.__predict_proba + '_'):
                            predict_probas.append(f)
                    predict_probas_df = df.data_frame[predict_probas]

                    value_data['Log Loss'] = metrics.log_loss(original_label_, predict_probas_df.get_values(),
                                                              labels=labels)
                    value_data['Jaccard Score'] = metrics.jaccard_score(original_label_, predict_label_,
                                                                        average='macro')
                evaluation['value_data'] = value_data
                result_list.append(evaluation)

            evaluation_result = json.dumps(result_list, cls=NpEncoder)
            # print('Mulit Classifier Evaluation: ', evaluation_result)
            output_map[OUTPUT_PORT_PREFIX + "01"] = EvaluationEntity(evaluation_result)
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
            return output_map
        except:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "03_00_08"  # 不支持的模型
            return output_map
