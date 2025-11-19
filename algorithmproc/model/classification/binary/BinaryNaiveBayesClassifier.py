#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryNaiveBayesClassifier.py
# @Author: huan_liu
# @Date  : 2019/8/1
# @Desc  : 二分类朴素贝叶斯模型
# @Desc  : 融合了GaussianNB，BernoulliNB，MultinomialNB，ComplementNB的方法
# @Desc  : 注意经过测试，MultinomialNB，ComplementNB不支持数据中有负数的情况

from sklearn.naive_bayes import GaussianNB, BernoulliNB, MultinomialNB, ComplementNB
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
from algorithmlibs.preprocesslib.DataFrameValueDetection import *

# BinaryNaiveBayesClassifier
class BinaryNaiveBayesClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame

        #请选择使用的方法
        self.__model_type = parameter["model_type"]
        # 根据不同的模型类型设置对应的参数
        if self.__model_type == "Gaussian":
            self.__var_smoothing = float(parameter["var_smoothing"])
        elif self.__model_type == "Bernoulli":
            self.__alpha = float(parameter["alpha"])
            self.__binarize = float(parameter["binarize"])
        elif self.__model_type == "Multinomial":
            self.__alpha = float(parameter["alpha"])
        elif self.__model_type == "ComplementNB":
            self.__alpha = float(parameter["alpha"])
            if parameter["norm"] == TRUE_STR or parameter["norm"] == TRUE_INT:
                self.__norm =True
            else:
                self.__norm = False
        else:
            pass
        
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
        # 根据不同的惩罚项 设置对应的参数
        if self.__model_type == "Gaussian":
            model_current_paramters["var_smoothing"] = self.__var_smoothing

        elif self.__model_type == "Bernoulli":
            model_current_paramters["alpha"] = self.__alpha
            model_current_paramters["binarize"] = self.__binarize

        elif self.__model_type == "Multinomial":
            model_current_paramters["alpha"] = self.__alpha

        elif self.__model_type == "ComplementNB":
            # L1和L2系数
            model_current_paramters["alpha"] = self.__alpha
            model_current_paramters["norm"] = self.__norm

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 训练集特征和标签划分
        train_y = self.__data_frame[self.__labelCol]  # 训练集标签
        train_X = self.__data_frame[self.__featuresCol]  # 训练集特征矩阵

        # 根据不同的模型类型设置对应的参数
        if self.__model_type == "Gaussian":
            # 设置模型参数
            try:
                model = GaussianNB(
                    var_smoothing=self.__var_smoothing
                )
            except Exception as e:
                print(e)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

            # 训练模型
            try:
                model.fit(train_X,train_y)
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
                return output_map

        elif self.__model_type == "Bernoulli":
            # 设置模型参数
            try:
                model = BernoulliNB(
                    alpha=self.__alpha,
                    binarize= self.__binarize
                )
            except Exception as e:
                print(e)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

            # 训练模型
            try:
                model.fit(train_X, train_y)
            except Exception:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
                return output_map


        elif self.__model_type == "Multinomial":
            # 设置模型参数
            try:
                model = MultinomialNB(
                    alpha=self.__alpha,
                )
            except Exception as e:
                print(e)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

            # @Desc  : 注意经过测试，MultinomialNB，ComplementNB不支持数据中有负数的情况
            NegativeCol = DataFrameValueDetection(self.__data_frame).GetDFHasNegative()
            if len(NegativeCol) != 0:  # 说明存在负数列
                print("训练数据中含有负值列：", NegativeCol)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_07"
                return output_map

            else:  # 说明不存在负数列
                # 正常训练模型
                try:
                    model.fit(train_X, train_y)
                except Exception:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
                    return output_map

        elif self.__model_type == "ComplementNB":

            # 设置模型参数
            try:
                model = ComplementNB(
                    alpha=self.__alpha,
                    norm=self.__norm,
                )
            except Exception as e:
                print(e)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
                return output_map

            # @Desc  : 注意经过测试，MultinomialNB，ComplementNB不支持数据中有负数的情况
            NegativeCol=DataFrameValueDetection(self.__data_frame).GetDFHasNegative()
            if len(NegativeCol)!=0:#说明存在负数列
                print("训练数据中含有负值列：",NegativeCol)
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_07"
                return output_map

            else:#说明不存在负数列
                # 正常训练模型
                try:
                    model.fit(train_X, train_y)
                except Exception:
                    output_map[ALGORITHM_EXECUTE_RESULT] = 0
                    output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
                    return output_map


        else:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
            return output_map

        # 定义模型名称
        model_name = "BinaryNaiveBayesClassifier"

        # 定义模型类别
        model_type = BINARY_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BinaryNaiveBayesClassifierParamtersSpace[self.__model_type]

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label

        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回
        out_model_entity = ModelEntity(
            model=model,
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