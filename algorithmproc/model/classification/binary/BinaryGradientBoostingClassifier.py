#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryGradientBoostingClassifier.py
# @Author: huan_liu
# @Date  : 2019/8/1
# @Desc  : 二分类GBDT算子

from sklearn.ensemble import GradientBoostingClassifier
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# 二分类GBDT模型
class BinaryGradientBoostingClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame
        self.__loss = parameter["loss"]
        self.__learning_rate = float(parameter["learning_rate"])
        self.__n_estimators = int(parameter["n_estimators"])
        self.__criterion = parameter["criterion"]
        self.__max_depth = int(parameter["max_depth"])
        self.__min_samples_split = int(parameter["min_samples_split"])
        self.__min_samples_leaf = int(parameter["min_samples_leaf"])
        self.__min_impurity_decrease = float(parameter["min_impurity_decrease"])
        self.__min_impurity_split = float(parameter["min_impurity_split"])
        self.__validation_fraction = float(parameter["validation_fraction"])
        # 是否提前停止
        if int(parameter["n_iter_no_change"]) < 0:
            self.__n_iter_no_change = None
        else:
            self.__n_iter_no_change = int(parameter["n_iter_no_change"])

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["loss"] = self.__loss
        model_current_paramters["learning_rate"] = self.__learning_rate
        model_current_paramters["n_estimators"] = self.__n_estimators
        model_current_paramters["criterion"] = self.__criterion
        # model_current_paramters["n_estimators"] = self.__n_estimators
        model_current_paramters["max_depth"] = self.__max_depth
        model_current_paramters["min_samples_split"] = self.__min_samples_split
        model_current_paramters["min_samples_leaf"] = self.__min_samples_leaf
        model_current_paramters["min_impurity_decrease"] = self.__min_impurity_decrease
        model_current_paramters["min_impurity_split"] = self.__min_impurity_split
        model_current_paramters["validation_fraction"] = self.__validation_fraction
        model_current_paramters["n_iter_no_change"] = self.__n_iter_no_change

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            model = GradientBoostingClassifier(**model_current_paramters)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "BinaryGradientBoostingClassifier"

        # 定义模型类别
        model_type = BINARY_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BinaryGradientBoostingClassifierParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label

        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回

        input_model_entity = ModelEntity(model=model, model_name=model_name, model_type=model_type,
                                         model_predict_label_method=model_predict_label_method,
                                         model_predict_proba_method=model_predict_proba_method,
                                         model_fit_params=fit_params,
                                         model_paramters_space=model_parameters_json,
                                         model_current_paramters=model_current_paramters_json)
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                            self.__other_param)

        out_model_entity = ModelTrainRequest(input_model_entity, input_data_entity).algorithm_process()

        # # 定义模型训练完成后的输出,打印模型训练成功
        # predict_y = model.predict(train_X)
        # print("{} 模型训练成功, 其中选择的方法为 {}".format(model_name, model_type))
        # print("训练样本的预测值为 \n{}".format(predict_y))

        # 判断返回的模型是否是None
        if out_model_entity.model == None:

            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_10"
            return output_map

        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 =out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
