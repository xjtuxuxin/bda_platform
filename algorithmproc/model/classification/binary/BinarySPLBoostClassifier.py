#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinarySPLBoostClassifier.py
# @Author: huan_liu
# @Date  : 2020/8/13
# @Desc  : 二分类SPLBoost

from algorithmlibs.modellib.SPLBoost.SPLBoost import SPLBoost
from common.ConstVariables import *
from dataprocentity.ModelEntity import *
from sklearn.model_selection import train_test_split
from common.ConstVariables import *
from common.ModelParamters import *
from sklearn import metrics
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *

# 二分类SPLBoost模型
class BinarySPLBoostClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):

        self.__lamb = float(parameter["lamb"])                                                # 自步算法中的λ
        self.__iteration = int(parameter["iteration"])                                      # SPLBoost中的迭代次数
        self.__inneriteration = int(parameter["inneriteration"])                            # SPLBoost中每一个弱分类器迭代的次数
        self.__max_depth = int(parameter["max_depth"])                                    # 每个弱分类器的最大树深度
        if self.__max_depth < 0:
            self.__max_depth = None

        # self.__criterion = parameter["criterion"]
        # self.__splitter = parameter["splitter"]
        # self.__max_features = parameter["max_features"]
        # self.__min_samples_split = int(parameter["min_samples_split"])
        # self.__min_samples_leaf = int(parameter["min_samples_leaf"])
        # self.__min_impurity_decrease = float(parameter["min_impurity_decrease"])
        # self.__min_impurity_split = float(parameter["min_impurity_split"])

        # self.__train = parameter["train"] #根据前端所处的界面级数进行相关操作
        # if  self.__train == TRUE_STR or self.__train == TRUE_INT:
        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

        self.__cat_features = data_frame_enitity.other_param.cat_features_col
        self.__featuresCol = data_frame_enitity.other_param.features_col
        self.__labelCol = data_frame_enitity.other_param.label_col

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        #当前模型参数值
        model_current_paramters = {}

        model_current_paramters["lamb"] = self.__lamb
        model_current_paramters["iteration"] = self.__iteration
        model_current_paramters["inneriteration"] = self.__inneriteration
        model_current_paramters["max_depth"] = self.__max_depth

        # model_current_paramters["splitter"] = self.__splitter
        # model_current_paramters["max_features"] = self.__max_features
        # model_current_paramters["criterion"] = self.__criterion
        # model_current_paramters["max_depth"] = self.__max_depth
        # model_current_paramters["min_samples_split"] = self.__min_samples_split
        # model_current_paramters["min_samples_leaf"] = self.__min_samples_leaf
        # model_current_paramters["min_impurity_decrease"] = self.__min_impurity_decrease
        # model_current_paramters["min_impurity_split"] = self.__min_impurity_split

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            dtmodel = SPLBoost(**model_current_paramters)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map


        # 定义模型名称
        model_name = "BinarySPLBoostClassifier"

        # 定义模型类别
        model_type = BINARY_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BinarySPLBoostClassifierParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label

        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回

        input_model_entity = ModelEntity(model=dtmodel, model_name=model_name, model_type=model_type,
                                         model_predict_label_method=model_predict_label_method,
                                         model_predict_proba_method=model_predict_proba_method,
                                         model_fit_params=fit_params,
                                         model_paramters_space=model_parameters_json,
                                         model_current_paramters=model_current_paramters_json)

        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                            self.__other_param)

        out_model_entity = ModelTrainRequest(input_model_entity, input_data_entity).algorithm_process()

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

