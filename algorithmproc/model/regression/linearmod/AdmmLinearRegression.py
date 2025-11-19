#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : AdmmLinearRegression.py
# @Author: linasun
# @Date  : 2020/5/23
# @Desc  : Admm方法求解带有L1/2和ElasticNet正则项的线性回归算子

from algorithmlibs.modellib.AdmmRegressionWithLinear import AdmmRegressionWithLinear
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *


class AdmmLinearRegressionRequest:

    def __init__(self, parameter, data_frame_enitity):

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

        # maxIter = 100, tolerance = 1e-10, alpha=1.0, step = 1e-5, lamb = 0.1,beta=0.1
        self.__max_iter = int(parameter["maxIter"])  # 迭代次数
        self.__tolerance = float(parameter["tolerance"])  # 误差阈值
        self.__alpha = float(parameter["alpha"])  # L1正则化权重
        self.__step = float(parameter["step"])  # 初始化步长
        self.__lamb = float(parameter["lamb"])  # 正则化参数
        self.__beta = float(parameter["beta"])  # 罚参数
        self.__key = parameter["key"]

        # 根据不同的正则化类型设置对应的参数
        if self.__key == "L1/2":
            self.__alpha = 0

        elif self.__key == "ElasticNet":
            self.__alpha = float(parameter["alpha"])
        else:
            pass


    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["maxIter"] = self.__max_iter
        model_current_paramters["tolerance"] = self.__tolerance
        model_current_paramters["alpha"] = self.__alpha
        model_current_paramters["step"] = self.__step
        model_current_paramters["lamb"] = self.__lamb
        model_current_paramters["beta"] = self.__beta
        model_current_paramters["key"] = self.__key
        if self.__key == "L1/2":
            model_current_paramters["alpha"] = self.__alpha
        elif self.__key == "ElasticNet":
            model_current_paramters["alpha"] = self.__alpha

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            admmlinearregressionmodel = AdmmRegressionWithLinear(
                maxIter=self.__max_iter,
                tolerance=self.__tolerance,
                step=self.__step,
                lamb=self.__lamb,
                beta = self.__beta,
                key = self.__key,
                alpha=self.__alpha
            )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        # 定义模型名称
        model_name = "AdmmLinearRegression"

        # 定义模型类别
        model_type = REGRESSION

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = AdmmWithLinearRegressionParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label
        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA_NUll

        # 处理成功，将结果返回
        input_model_entity = ModelEntity(model=admmlinearregressionmodel, model_name=model_name, model_type=model_type,
                                         model_predict_label_method=model_predict_label_method,
                                         model_predict_proba_method=model_predict_proba_method,
                                         model_fit_params=fit_params,
                                         model_paramters_space=model_parameters_json,
                                         model_current_paramters=model_current_paramters_json)
        input_data_entity = DataFrameEntity(self.__data_frame, self.__data_frame.shape, self.__data_frame.columns,
                                            self.__other_param)

        out_model_entity = ModelTrainRequest(input_model_entity, input_data_entity).algorithm_process()

        weight = np.mean(out_model_entity.model.get_value())

        if (np.isnan(weight) or np.isinf(weight)) :
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_08"
        else:
            output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # 判断返回的模型是否是None
        if out_model_entity.model == None:

            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_10"
            return output_map


        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01

        return output_map

