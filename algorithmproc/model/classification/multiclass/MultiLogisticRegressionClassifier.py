#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : MultiLogisticRegressionClassifier.py
# @Author: huan_liu
# @Date  : 2019/7/31
# @Desc  :多分类逻辑回归算子,包含L1，L2，L1+L2

from sklearn.linear_model import LogisticRegression
from dataprocentity.ModelEntity import *
from common.ConstVariables import *
from common.ModelParamters import *
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
import warnings

warnings.filterwarnings('ignore')

# MultiLogisticRegressionClassifier
class MultiLogisticRegressionClassifierRequest:

    def __init__(self, parameter, data_frame_enitity):
        # self.__data_frame = data_frame_enitity.data_frame
        # self.__parameter = parameter
        # 是否使用截距，默认True
        if parameter["fit_intercept"] == FALSE_STR or parameter["fit_intercept"] == FALSE_INT:
            self.__fit_intercept = False
        else:
            self.__fit_intercept = True
        self.__max_iter = int(parameter["max_iter"])  # 迭代次数
        self.__penalty_type = parameter["penalty_type"]

        # 根据不同的惩罚项 设置对应的参数
        if self.__penalty_type == "none":
            self.__solver = parameter["solver"]  # 求解方法
            self.__C = 1.0
            self.__l1_ratio = None

        elif self.__penalty_type == "l1":
            self.__l1_reg = float(parameter["l1_reg"])  # L1项系数
            self.__solver = parameter["solver"]  # 求解方法
            # 模型用到的参数
            self.__C = 1.0 / self.__l1_reg
            self.__l1_ratio = 1
        elif self.__penalty_type == "l2":
            self.__l2_reg = float(parameter["l2_reg"])  # L2正则项的系数
            self.__solver = parameter["solver"]  # 求解方法
            # 模型用到的参数
            self.__C = 1.0 / self.__l2_reg
            self.__l1_ratio = 0
        elif self.__penalty_type == "elasticnet":
            # L1和L2系数
            self.__l1_ratio = float(parameter["l1_ratio"])  # elasticnet中L1项系数，L2项系数为1-l1_ratio
            self.__reg = float(parameter["reg"])  # 正则项强度
            self.__solver = parameter["solver"]  # 求解方法
            # 模型用到的参数
            self.__C = 1.0 / self.__reg
        else:
            pass

        self.__data_frame = data_frame_enitity.data_frame
        self.__other_param = data_frame_enitity.other_param

    def algorithm_process(self):
        # print("模型参数为{}, 其中C {}".format(self.__parameter, self.__C))
        # 定义返回结果
        output_map = {}

        # 当前模型参数值
        model_current_paramters = {}
        model_current_paramters["fit_intercept"] = self.__fit_intercept
        model_current_paramters["max_iter"] = self.__max_iter
        model_current_paramters["penalty_type"] = self.__penalty_type

        # 根据不同的惩罚项 设置对应的参数
        if self.__penalty_type == "none":
            model_current_paramters["solver"] = self.__solver
            model_current_paramters["C"] = self.__C
            model_current_paramters["l1_ratio"] = self.__l1_ratio

        elif self.__penalty_type == "l1":
            model_current_paramters["solver"] = self.__solver
            model_current_paramters["C"] = self.__C
            model_current_paramters["l1_ratio"] = self.__l1_ratio
            model_current_paramters["l1_reg"] = self.__l1_reg

        elif self.__penalty_type == "l2":
            model_current_paramters["solver"] = self.__solver
            model_current_paramters["C"] = self.__C
            model_current_paramters["l1_ratio"] = self.__l1_ratio
            model_current_paramters["l2_reg"] = self.__l2_reg

        elif self.__penalty_type == "elasticnet":
            # L1和L2系数
            model_current_paramters["solver"] = self.__solver
            model_current_paramters["C"] = self.__C
            model_current_paramters["l1_ratio"] = self.__l1_ratio
            model_current_paramters["reg"] = self.__reg

        model_current_paramters_json = json.dumps(model_current_paramters, cls=NpEncoder)
        print("model_current_paramters_json:", model_current_paramters_json)

        # 设置模型参数
        try:
            model = LogisticRegression(
                fit_intercept=self.__fit_intercept,
                max_iter=self.__max_iter,
                penalty=self.__penalty_type,
                C=self.__C,
                multi_class='multinomial',
                l1_ratio = self.__l1_ratio,
                solver = self.__solver
            )
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map


        # 定义模型名称
        model_name = "MultiLogisticRegressionClassifier"

        # 定义模型类别
        model_type = MUTI_CLASSIFIER

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = BinaryLogisticRegressionClassifierParamtersSpace[self.__penalty_type]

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

        # 判断返回的模型是否是None
        if out_model_entity.model == None:

            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_10"
            return output_map

        # 处理成功，将结果返回
        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map