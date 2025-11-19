#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryGCForestClassifier.py
# @Author: huan_liu
# @Date  : 2019/7/3
# @Desc  : 二分类GCForest

from algorithmlibs.modellib.gcforest.gcforest import GCForest
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


# 二分类GCForest模型
class BinaryGCForestClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):
        self.__config = {}
        ca_config = {}
        ca_config["random_state"] = int(parameter["random_state"])
        ca_config["max_layers"] = int(parameter["max_layers"])
        ca_config["early_stopping_rounds"] =  int(parameter["early_stopping_rounds"])
        ca_config["n_classes"] = int(parameter["n_classes"])
        estimators = []
        if len(parameter["estimators_type"]) > 0:
            for estimator in parameter["estimators_type"]:
                estimatordic = {}
                estimatordic['n_folds'] = parameter['estimators_n_folds']
                estimatordic['type'] = estimator
                if estimator =="XGBClassifier":
                    estimatordic['n_estimators'] = parameter['estimators_n_estimators']
                    estimatordic['max_depth'] = parameter['estimators_max_depth']
                    estimatordic['objective'] = "binary:logistic"
                    estimatordic['silent'] = True
                    estimatordic['nthread'] = -1
                    estimatordic['learning_rate'] = parameter['estimators_learning_rate']
                elif estimator == "RandomForestClassifier":
                    estimatordic['n_estimators'] = parameter['estimators_n_estimators']
                    estimatordic['max_depth'] = parameter['estimators_max_depth']
                    estimatordic['n_jobs'] = -1
                elif estimator == "ExtraTreesClassifier":
                    estimatordic['n_estimators'] = parameter['estimators_n_estimators']
                    estimatordic['max_depth'] = parameter['estimators_max_depth']
                    estimatordic['n_jobs'] = -1
                else:
                    pass
                estimators.append(estimatordic)

        ca_config["estimators"] = estimators
        self.__config["cascade"] = ca_config

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}
        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["random_state"] = self.__config["cascade"]["random_state"]
        model_current_paramters["max_layers"] = self.__config["cascade"]["max_layers"]
        model_current_paramters["early_stopping_rounds"] = self.__config["cascade"]["early_stopping_rounds"]
        model_current_paramters["n_classes"] = self.__config["cascade"]["n_classes"]
        model_current_paramters["estimators"] = self.__config["cascade"]["estimators"]

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            gc = GCForest(self.__config)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "BinaryGCForestClassifier"

        # 定义模型类别
        model_type = BINARY_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BinaryGCForestClassifierParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=gc, model_name=model_name, model_type=model_type,
                                                          model_predict_label_method=model_predict_label_method,
                                                          model_predict_proba_method=model_predict_proba_method,
                                                          model_fit_params=fit_params,
                                                          model_paramters_space=model_parameters_json,
                                                          model_current_paramters=model_current_paramters_json)
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,self.__other_param)

        out_model_entity = ModelTrainRequest(input_model_entity,input_data_entity).algorithm_process()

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
