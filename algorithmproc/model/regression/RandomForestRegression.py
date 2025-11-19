#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : RandomForestRegression.py
# @Author: huan_liu
# @Date  : 2019/7/12
# @Desc  : RandomForest 回归

# !/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : MultiRandomForestClassifier.py
# @Author: huan_liu
# @Date  : 2019/7/12
# @Desc  : 多分类RandomForest

from sklearn.ensemble import RandomForestRegressor
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *

# 多分类RandomForest模型
class RandomForestRegressionRequest:

    def __init__(self, parameter, data_frame_enitity):

        self.__n_estimators = int(parameter["n_estimators"])
        self.__criterion = parameter["criterion"]
        self.__max_depth = int(parameter["max_depth"])
        if self.__max_depth < 0:
            self.__max_depth = None
        self.__min_samples_split = int(parameter["min_samples_split"])
        self.__min_samples_leaf = int(parameter["min_samples_leaf"])
        self.__min_impurity_decrease = float(parameter["min_impurity_decrease"])
        self.__min_impurity_split = float(parameter["min_impurity_split"])
        if parameter["oob_score"] == FALSE_STR or parameter["oob_score"] == FALSE_INT:
            self.__oob_score = False
        else:
            self.__oob_score = True
        if parameter["bootstrap"] == FALSE_STR or parameter["bootstrap"] == FALSE_INT:
            self.__bootstrap = False
        else:
            self.__bootstrap = True

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["oob_score"] = self.__oob_score
        model_current_paramters["bootstrap"] = self.__bootstrap
        model_current_paramters["n_estimators"] = self.__n_estimators
        model_current_paramters["criterion"] = self.__criterion
        model_current_paramters["max_depth"] = self.__max_depth
        model_current_paramters["min_samples_split"] = self.__min_samples_split
        model_current_paramters["min_samples_leaf"] = self.__min_samples_leaf
        model_current_paramters["min_impurity_decrease"] = self.__min_impurity_decrease
        model_current_paramters["min_impurity_split"] = self.__min_impurity_split

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            rfmodel = RandomForestRegressor(**model_current_paramters, n_jobs = -1) # 增加n_jobs=-1，表示用所有并行核，20210203
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "RandomForestRegression"

        # 定义模型类别
        model_type = REGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = RandomForestRegressionParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称

        model_predict_label_method = PREDICT

        # 回归没有输出每一类label的概率的功能
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=rfmodel, model_name=model_name, model_type=model_type,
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
