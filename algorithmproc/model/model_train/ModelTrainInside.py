#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ModelTrain.py
# @Author: huan_liu
# @Date  : 2019/10/17
# @Desc  : 模型训练

from common.ConstVariables import *
from dataprocentity.EvaluationEntity import EvaluationEntity
from Utils.NpEncoder import *
from dataprocentity.ModelEntity import *
from dataprocentity.DataFrameEntity import *
from sklearn.model_selection import train_test_split
from common.ConstVariables import *
from common.ErrorCodeDefine import *
from sklearn.model_selection import cross_validate
import numpy as np
from algorithmlibs.modellib.FistaRegressionWithHalf import FistaRegressionWithHalf
from algorithmlibs.modellib.gcforest.gcforest import GCForest

# ModelTrain模型
class ModelTrainRequest:

    def __init__(self, Train_model_entity, data_frame_enitity):

        # 获取算子参数
        # self.__k_state = parameter['k_state']
        # self.__K = parameter['K']
        # self.__scoring = parameter['scoring']
        # 模型结构参数
        self.__model = Train_model_entity.model  # 当前的模型
        self.__model_name = Train_model_entity.model_name  # 模型名称
        self.__model_type = Train_model_entity.model_type  # 模型类型（二/多分类、回归、聚类）
        self.__model_predict_label_method = Train_model_entity.model_predict_label_method  # 模型预测标签方法函数
        self.__model_predict_proba_method = Train_model_entity.model_predict_proba_method  # 模型预测概率方法函数
        self.__model_paramters_space = Train_model_entity.model_paramters_space,
        self.__model_current_paramters = Train_model_entity.model_current_paramters,
        self.__model_fit_params = Train_model_entity.model_fit_params  # 模型fit时额外需要的输入

        self.__model_data_frame = Train_model_entity.model_data_frame
        self.__model_feature_col = Train_model_entity.model_feature_col  # 模型训练数据的特征列 []
        self.__model_label_col = Train_model_entity.model_label_col  # 模型训练数据的标签列 []
        self.__model_categroy_col = Train_model_entity.model_categroy_col  # 记录模型训练数据中的类别列

        self.__model_k_flod = Train_model_entity.model_k_flod  # 判断模型是否进行了K折交叉验证
        self.__model_k_flod_score = Train_model_entity.model_k_flod_score  # 记录模型经过K-flod后的评价参数 []
        self.__model_k_flod_evaluation = Train_model_entity.model_k_flod_evaluation  # K折交叉验证的指标均值和方差输出
        self.__model_k_flod_evaluation_detail = Train_model_entity.model_k_flod_evaluation_detail  # K折交叉验证的细节输出

        # 获取数据信息
        self.__data_frame = data_frame_enitity.data_frame
        self.__cat_features = data_frame_enitity.other_param.cat_features_col
        self.__featuresCol = data_frame_enitity.other_param.features_col
        self.__labelCol = data_frame_enitity.other_param.label_col
        self.__data_k_flod = data_frame_enitity.other_param.data_k_flod
        self.__data_k_flod_score = data_frame_enitity.other_param.data_k_flod_score

    def algorithm_process(self):

        # 定义最终返回的BestModel
        BestModel = None
        
        # 训练集特征和标签划分
        if self.__model_type != CLUSTER:
            try:
                train_y = self.__data_frame[self.__labelCol[0]]  # 训练集标签
            except Exception:
                print("error:", PIPELINE_ERROR_CODE["02_00_02"])
        try:
            train_X = self.__data_frame[self.__featuresCol]  # 训练集特征矩阵
        except Exception:
            print("error:", PIPELINE_ERROR_CODE["02_00_01"])

        # 将特征列和标签列的信息传入模型
        self.__model_data_frame = self.__data_frame
        self.__model_feature_col = self.__featuresCol
        self.__model_label_col = self.__labelCol
        self.__model_categroy_col = self.__cat_features

        # fit额外参数,为catboost和lightgbm增加指定类别列的相关信息
        if self.__model_name in MODEL_WITH_CATEGORY.keys():
            self.__model_fit_params[str(MODEL_WITH_CATEGORY[self.__model_name])] = self.__cat_features

        # 将Data中携带的 KFlod交叉验证的信息赋值给Model
        self.__model_k_flod = self.__data_k_flod
        self.__model_k_flod_score = self.__data_k_flod_score

        # 判断是否进行K折交叉验证
        if self.__data_k_flod != None:
            if self.__model_type != CLUSTER:
                try:
                    # 进行K折交叉验证训练
                    KFoldEvaluationDetail = cross_validate(self.__model, train_X, train_y,
                                                           scoring=self.__model_k_flod_score, cv=self.__model_k_flod,
                                                           return_train_score=False, fit_params=self.__model_fit_params)
                    # K折评估结果转换
                    self.__model_k_flod_evaluation_detail = json.dumps(KFoldEvaluationDetail, cls=NpEncoder)
                    print('model_k_flod_evaluation_detail: ', self.__model_k_flod_evaluation_detail)

                    # K折评估结果的均值和方差结果保存
                    KFoldEvaluation = {}
                    for score in self.__model_k_flod_score:
                        KFoldEvaluation[score + '_mean'] = np.mean(KFoldEvaluationDetail["test_" + score])
                        KFoldEvaluation[score + '_var'] = np.var(KFoldEvaluationDetail["test_" + score])

                    # 定义Model返回的KFlod均值方差信息
                    self.__model_k_flod_evaluation = {}
                    self.__model_k_flod_evaluation["k"] = self.__model_k_flod
                    self.__model_k_flod_evaluation["value_data"] = KFoldEvaluation
                    self.__model_k_flod_evaluation = json.dumps(self.__model_k_flod_evaluation, cls=NpEncoder)
                    print('model_k_flod_evaluation: ', self.__model_k_flod_evaluation)
                    print("{} 模型——{}折交叉验证训练成功！".format(self.__model_name, self.__model_k_flod))
                except Exception:
                    print("error:", PIPELINE_ERROR_CODE["02_00_05"])
            else:
                print("error:", PIPELINE_ERROR_CODE["02_00_06"])

        # 用全部的数据集训练
        try:
            if self.__model_type != CLUSTER:
                if "GCForest" in self.__model_name:
                    X_train_enc = self.__model.fit_transform(train_X.values, train_y.values)
                    Model = self.__model
                else:
                    self.__model.fit(train_X, train_y, **self.__model_fit_params)
                    Model = self.__model
            else:
                self.__model.fit(train_X, **self.__model_fit_params)
                Model = self.__model
        except Exception as e:
            print(e)
            Model = None
            print("error:",PIPELINE_ERROR_CODE["02_00_04"])

        print("{} 模型使用全量数据训练成功！".format(self.__model_name))

        # 寻找BestModel
        BestModel = Model

        # o1 定义返回的指标JSON
        output_model_entity = ModelEntity(
            model=BestModel,
            model_name=self.__model_name,
            model_type=self.__model_type,
            model_feature_col=self.__model_feature_col,
            model_label_col=self.__model_label_col,
            model_predict_label_method=self.__model_predict_label_method,
            model_predict_proba_method=self.__model_predict_proba_method,
            model_fit_params=self.__model_fit_params,
            model_k_flod_evaluation=self.__model_k_flod_evaluation,
            model_k_flod_evaluation_detail=self.__model_k_flod_evaluation_detail,
            model_k_flod=self.__model_k_flod,
            model_k_flod_score=self.__model_k_flod_score,
            model_paramters_space=self.__model_paramters_space,
            model_current_paramters=self.__model_current_paramters,
            model_categroy_col=self.__model_categroy_col,
            model_data_frame=self.__data_frame
        )
        return output_model_entity
