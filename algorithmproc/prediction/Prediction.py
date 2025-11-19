#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : Prediction.py
# @Author: yuegd 
# @Date  : 2019/7/5 
# @Desc  : 模型预测算子，适用于二分类、多分类和归回模型。输入1：模型，输入2：数据，输出1：预测后数据

import numpy as np
import pandas as pd
# import torch
# from torch.autograd import Variable
import rpy2
import os
import rpy2.robjects as robjects
from rpy2.robjects import pandas2ri

from algorithmlibs.modellib.pic import pic
from common.ConstVariables import *
from dataprocentity.ArrayEntity import *
from dataprocentity.DataFrameEntity import DataFrameEntity
from algorithmlibs.modellib.VBVS.predict import *
from sklearn.preprocessing import scale

class Prediction:

    def __init__(self, parameter, predict_model_entity, enitity):
        self.__predict_model = predict_model_entity.model
        self.__model_type = predict_model_entity.model_type
        self.__model_name = predict_model_entity.model_name
        self.__model_paramter = predict_model_entity.model_current_paramters[0]
        self.__predict_label_name = parameter['predict_result_name']
        if isinstance(enitity, ArrayEntity):
            self.__sliding_array = enitity.array
            self.__other_param = enitity.other_param
            if "input_size" in predict_model_entity.model_current_paramters[0]:
                self.__input_size = predict_model_entity.model_current_paramters[0]['input_size']
                self.__output_size = predict_model_entity.model_current_paramters[0]['output_size']
            # if "p" in predict_model_entity.model_current_paramters[0]:
            #     self.__p = predict_model_entity.model_current_paramters[0]['p']
            # if "key" in predict_model_entity.model_current_paramters[0]:
            #     self.__key = predict_model_entity.model_current_paramters[0]['key']
        else:
            self.__data_frame = enitity.data_frame
            self.__keep_original_column = parameter['keep_original_column']
            self.__predict_proba_name = parameter['predict_proba_name']

            self.__model_feature_col = predict_model_entity.model_feature_col
            if predict_model_entity.model_label_col is not None and len(predict_model_entity.model_label_col) > 0:
                self.__model_label_col = predict_model_entity.model_label_col[0]
            else:
                self.__model_label_col = None
            self.__model_predict_label_method = predict_model_entity.model_predict_label_method
            self.__model_predict_proba_method = predict_model_entity.model_predict_proba_method
            # 处理类似多分类决策树类似情况，有proba_method，但是没有对应的proba_name，就不再去输出概率列。
            if self.__predict_proba_name == 'None':
                self.__model_predict_proba_method = None

    def algorithm_process(self):
        # 定义返回结果:o1端口返回预测的data_frame
        output_map = dict()
        # LSTM专用
        # if (self.__model_type == "LSTM"):
        #     try:
        #         # 转化为预测模式
        #         net = self.__predict_model
        #         net = net.eval()  # 转换成测试模式
        #
        #         original_X = self.__sliding_array[0].reshape(-1, 1, self.__input_size)
        #         original_Y = self.__sliding_array[1].reshape(-1, 1, self.__output_size)
        #         original_x = torch.from_numpy(original_X).double()
        #         original_y = torch.from_numpy(original_Y).double()
        #         var_x = Variable(original_x).float()
        #
        #         pred_result = net(var_x)  # 预测结果
        #
        #         # 改变输出的格式
        #         pred_result = pred_result.view(-1).data.numpy()
        #         original_result = original_y.view(-1).data.numpy()
        #
        #         # 画出实际结果和预测的结果
        #         # plt.plot(pred_result, 'r', label='prediction')
        #         # plt.plot(original_result, 'b', label='real')
        #         # plt.legend(loc='best')
        #         # plt.show()
        #
        #         original_df = pd.DataFrame(original_result,
        #                                    dtype=np.float64, columns=['label'])
        #         predict_df = pd.DataFrame(pred_result,
        #                                   dtype=np.float64, columns=[self.__predict_label_name])
        #         data_frame = pd.concat([predict_df, original_df], axis=1)
        #         output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
        #                                                                 data_frame.columns)
        #         output_map[ALGORITHM_EXECUTE_RESULT] = 1
        #         return output_map
        #     except Exception:
        #         output_map[ALGORITHM_EXECUTE_RESULT] = 0
        #         output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
        #         return output_map
        if (self.__model_type == "AutoRegression"):
            try:
                model = self.__predict_model
                pred_result = model.predict(self.__sliding_array)
                # pred_result = [round(i, 4) for i in pred_result_list]
                original_result = np.transpose(self.__sliding_array[1].reshape(-1, 1))[0]
                # 画出实际结果和预测的结果
                # plt.plot(pred_result, 'r', label='prediction')
                # plt.plot(original_result, 'b', label='real')
                # plt.legend(loc='best')
                # plt.show()

                original_df = pd.DataFrame(original_result,
                                           dtype=np.float64, columns=['label'])
                predict_df = pd.DataFrame(pred_result,
                                          dtype=np.float64, columns=[self.__predict_label_name])
                data_frame = pd.concat([predict_df, original_df], axis=1)
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map
        if (self.__model_name == "BinaryRsBartClassifier"):
            try:
                model = self.__predict_model

                # 定位到工程的根目录
                base_path = os.path.abspath(os.path.dirname(os.path.realpath(
                    __file__)) + os.path.sep + ".." + os.path.sep + "..")
                robjects.r.source(base_path + '/algorithmlibs/modellib/predict.R')

                dframe = self.__data_frame
                values_X = dframe[self.__model_feature_col]
                modelist = model[0]
                ind = model[1]
                pandas2ri.activate()
                B = self.__model_paramter['B']
                a = robjects.r.predict(modelist, ind, values_X, B)
                pred_result = np.asarray(a)


                dframe = self.__data_frame
                if self.__model_label_col is not None:
                    original_df = dframe[[self.__model_label_col]]
                    original_other = original_df.values[original_df.values!=1][0]
                    pred_result[pred_result !=1]=original_other
                predict_df = pd.DataFrame(pred_result, index=original_df.index,
                                          dtype=np.int64, columns=[self.__predict_label_name])
                data_frame = pd.concat([predict_df, original_df], axis=1)
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map
        if (self.__model_name == "BinaryVBVSClassifier"):
            try:
                model = self.__predict_model
                dframe = self.__data_frame
                values_X = dframe[self.__model_feature_col]
                predict_label = predict(values_X, model)

                pred_result = np.asarray(predict_label)

                dframe = self.__data_frame
                if self.__model_label_col is not None:
                    original_df = dframe[[self.__model_label_col]]
                    original_other = original_df.values[original_df.values != 1][0]
                    pred_result[pred_result != 1] = original_other
                predict_df = pd.DataFrame(pred_result, index=original_df.index,
                                          dtype=np.int64, columns=[self.__predict_label_name])
                data_frame = pd.concat([predict_df, original_df], axis=1)
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

        if (self.__model_name == "MogLinearRegression"):
            try:
                model = self.__predict_model
                dframe = self.__data_frame
                values_X = dframe[self.__model_feature_col]
                predict_label = np.dot(values_X, model)
                pred_result = np.asarray(predict_label)

                dframe = self.__data_frame
                if self.__model_label_col is not None:
                    original_df = dframe[[self.__model_label_col]]
                    # original_other = original_df.values[original_df.values != 1][0]
                    # pred_result[pred_result != 1] = original_other
                predict_df = pd.DataFrame(pred_result, index=original_df.index,
                                          dtype=np.float, columns=[self.__predict_label_name])
                data_frame = pd.concat([predict_df, original_df], axis=1)
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

        if (self.__model_name == "ELMOLSRegression"):
            try:
                model = self.__predict_model
                dframe = self.__data_frame
                values_X = dframe[self.__model_feature_col]
                values_X = scale(values_X)
                testrow, testcol = values_X.shape
                Weight = model[0]
                Bias = model[1]
                W0 = model[2]
                B0=model[3]
                TestDistance = np.dot(values_X, Weight) + np.tile(Bias, (testrow, 1))
                TestHiddenUnitOut = 1. / (1 + np.exp(-TestDistance))
                TestNNOut = np.dot(TestHiddenUnitOut, W0) + np.tile(B0, (1, testrow))
                pred_result = np.asarray(TestNNOut)[0]
                dframe = self.__data_frame
                if self.__model_label_col is not None:
                    original_df = dframe[[self.__model_label_col]]
                    # original_other = original_df.values[original_df.values != 1][0]
                    # pred_result[pred_result != 1] = original_other
                predict_df = pd.DataFrame(pred_result, index=original_df.index,
                                          dtype=np.float, columns=[self.__predict_label_name])
                data_frame = pd.concat([predict_df, original_df], axis=1)
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

        if (self.__model_name == "RsBartRegression"):
            try:
                model = self.__predict_model

                # 定位到工程的根目录
                base_path = os.path.abspath(os.path.dirname(os.path.realpath(
                    __file__)) + os.path.sep + ".." + os.path.sep + "..")
                robjects.r.source(base_path + '/algorithmlibs/modellib/predict_reg.R')

                dframe = self.__data_frame
                values_X = dframe[self.__model_feature_col]
                modelist = model[0]
                ind = model[1]
                pandas2ri.activate()
                B = self.__model_paramter['B']
                a = robjects.r.predict_reg(modelist, ind, values_X, B)
                pred_result = np.asarray(a)
                print("Predict is Success",pred_result)


                dframe = self.__data_frame
                if self.__model_label_col is not None:
                    original_df = dframe[[self.__model_label_col]]
                    # original_other = original_df.values[original_df.values!=1][0]
                    # pred_result[pred_result !=1]=original_other
                predict_df = pd.DataFrame(pred_result, index=original_df.index,
                                          dtype=np.float, columns=[self.__predict_label_name])
                data_frame = pd.concat([predict_df, original_df], axis=1)
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

        # 聚类使用
        if (self.__model_type == "Cluster"):
            dframe = self.__data_frame
            predict_df = dframe[self.__model_feature_col]

            # 预测label
            if self.__model_name == "PICCluster":
                k = self.__model_paramter['k']
                tol = self.__model_paramter['tol']
                predict_label = pic(points=predict_df, k=k, tol=tol)
            elif self.__model_name == "WFCCluster":
                # 生成各个尺度上的分类结果
                results = self.__predict_model.all_rs()
                resultsdic = {}
                for i, rs in enumerate(results):
                    resultsdic["scale_{}".format(i)] = rs[0].astype(np.int64)
                data_frame = pd.DataFrame(resultsdic)  # 将字典转换成为数据框
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            elif self.__model_predict_label_method == PREDICT:
                predict_label = self.__predict_model.fit_predict(predict_df)
            else:
                print(self.__model_predict_label_method)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_03"  # 暂不支持该预测Label方法，目前支持的方法为“predict”
                return output_map

            # 得到最终预测label
            predict_label = pd.DataFrame(predict_label, index=predict_df.index,
                                         dtype=np.int64, columns=[self.__predict_label_name])

            data_frame = pd.concat([predict_df, predict_label], axis=1)
            output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                    data_frame.columns)
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
            return output_map

        if "GCForest" in self.__model_name:
            try:
                predict_proba = None
                orgi_label = None

                # 判断模型类型是否支持
                if not self._validate_model_type(self.__model_type):
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_01"  # 当前模型预测不支持该类模型
                    return output_map
                if len(self.__model_feature_col) == 0:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_02"  # 数据中缺少特征列
                    return output_map

                dframe = self.__data_frame
                predict_df = dframe[self.__model_feature_col]
                if self.__model_label_col is not None:
                    orgi_label = dframe[[self.__model_label_col]]

                # 预测label
                if self.__model_predict_label_method == PREDICT:
                    predict_label = self.__predict_model.predict(predict_df.values)
                else:
                    print(self.__model_predict_label_method)
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_03"  # 暂不支持该预测Label方法，目前支持的方法为“predict”
                    return output_map

                # 确定预测label的属性
                predict_label_type = np.float64 if self.__model_type == REGRESSION else np.int64

                # 得到最终预测label
                predict_label = pd.DataFrame(predict_label, index=predict_df.index,
                                             dtype=predict_label_type, columns=[self.__predict_label_name])

                # 预测概率
                if self.__model_predict_proba_method is not None:
                    if self.__model_predict_proba_method == PREDICT_PROBA:
                        predict_proba = self.__predict_model.predict_proba(predict_df.values)
                    else:
                        print(self.__model_predict_label_method)
                        output_map[ALGORITHM_EXECUTE_RESULT] = 0
                        output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_04"  # 暂不支持该预测proba方法，目前支持的方法为“predict_proba”
                        return output_map

                    label_classes = sorted(list(set(predict_label[self.__predict_label_name])))
                    if len(label_classes) != predict_proba.shape[1]:  # label个数与实际不一致
                        output_map[ALGORITHM_EXECUTE_RESULT] = 0
                        output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_05"  # label个数与实际不一致
                        return output_map
                    proba_columns = []
                    for item in label_classes:
                        proba_columns.append(self.__predict_proba_name + "_" + str(item))
                    predict_proba = pd.DataFrame(predict_proba, index=predict_df.index, dtype=np.float64,
                                                 columns=proba_columns)
                # 组合拼装返回dataframe
                if self.__keep_original_column == TRUE_STR or self.__keep_original_column == TRUE_INT:
                    data_frame = pd.concat([self.__data_frame, predict_label, predict_proba], axis=1)
                else:
                    data_frame = pd.concat([orgi_label, predict_label, predict_proba], axis=1)
                output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                        data_frame.columns)
                output_map[ALGORITHM_EXECUTE_RESULT] = 1
                return output_map
            except:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_06"  # 模型预测其它错误
                return output_map

        try:
            predict_label = None
            predict_proba = None
            orgi_label = None

            # 判断模型类型是否支持
            if not self._validate_model_type(self.__model_type):
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_01"  # 当前模型预测不支持该类模型
                return output_map
            if len(self.__model_feature_col) == 0:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_02"  # 数据中缺少特征列
                return output_map

            dframe = self.__data_frame
            predict_df = dframe[self.__model_feature_col]
            if self.__model_label_col is not None:
                orgi_label = dframe[[self.__model_label_col]]

            # 预测label
            if self.__model_predict_label_method == PREDICT:
                predict_label = self.__predict_model.predict(predict_df)
            else:
                print(self.__model_predict_label_method)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_03"  # 暂不支持该预测Label方法，目前支持的方法为“predict”
                return output_map

            # 确定预测label的属性
            predict_label_type = np.float64 if self.__model_type == REGRESSION else np.int64

            # 得到最终预测label
            predict_label = pd.DataFrame(predict_label, index=predict_df.index,
                                         dtype=predict_label_type, columns=[self.__predict_label_name])

            # 预测概率
            if self.__model_predict_proba_method is not None:
                if self.__model_predict_proba_method == PREDICT_PROBA:
                    predict_proba = self.__predict_model.predict_proba(predict_df)
                    predict_proba = np.around(predict_proba, 5)     # 保留小数点后五位
                else:
                    print(self.__model_predict_label_method)
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_04"  # 暂不支持该预测proba方法，目前支持的方法为“predict_proba”
                    return output_map

                label_classes = None
                if self.__predict_model.classes_ is not None and len(self.__predict_model.classes_) > 0:
                    label_classes = self.__predict_model.classes_
                else:
                    label_classes = sorted(list(set(predict_label[self.__predict_label_name])))
                if len(label_classes) != predict_proba.shape[1]:  # label个数与实际不一致
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_05"  # label个数与实际不一致
                    return output_map
                proba_columns = []
                for item in label_classes:
                    if isinstance(item, float):
                        item = int(item)
                    proba_columns.append(self.__predict_proba_name + "_" + str(item))
                predict_proba = pd.DataFrame(predict_proba, index=predict_df.index, dtype=np.float64,
                                             columns=proba_columns)
            # 组合拼装返回dataframe
            if self.__keep_original_column == TRUE_STR or self.__keep_original_column == TRUE_INT:
                data_frame = pd.concat([self.__data_frame, predict_label, predict_proba], axis=1)
            else:
                data_frame = pd.concat([orgi_label, predict_label, predict_proba], axis=1)
            output_map[OUTPUT_PORT_PREFIX + "01"] = DataFrameEntity(data_frame, data_frame.shape,
                                                                    data_frame.columns)
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
            return output_map
        except:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "05_00_06"  # 模型预测其它错误
            return output_map

    def _validate_model_type(self, model_type):
        if model_type not in (BINARY_CLASSIFIER, MUTI_CLASSIFIER, REGRESSION):
            print("Invalid value of model_type={}: must be BINARY_CLASSIFIER, MUTI_CLASSIFIER, REGRESSION.".format(
                model_type))
            return False
        else:
            return True
