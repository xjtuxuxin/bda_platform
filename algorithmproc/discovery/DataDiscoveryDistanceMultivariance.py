#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : DataDiscoveryDistanceMultivariance.py
# @Author: lixing
# @Date  : 2019/7/8
# @Desc  : 多变量检验



from dataprocentity.DisplayEntity import DisplayEntity
from common.ConstVariables import *
import json
from Utils.NpEncoder import *
import os
import rpy2
os.environ['R_USER'] = os.path.abspath(os.path.join(rpy2.__file__, ".."))

import rpy2.robjects as robjects
from rpy2.robjects import pandas2ri
from rpy2.robjects.packages import importr


# 卡方检验


class DataDiscoveryDistanceMultivariance:

    def __init__(self, parameter, data_frame_enitity):
        self.__data_frame = data_frame_enitity.data_frame
        self.__independent_variable = parameter["independent_variable"]
        self.__dependent_variable = parameter["dependent_variable"]
        self.__method = parameter["method"]
        self.__variable_method = parameter["variable_method"]
        self.__alpha = parameter["alpha"]
    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        try:
            multivariance_json = []
            all_atrributes = []
            # 如果选择检验每个自变量和因变量之间的关系
            if self.__variable_method == "pairwise":
               for index in range(len(self.__independent_variable)):
                   attributes = []
                   attribute = self.__independent_variable[index]
                   attributes.append(attribute)
                   attributes.append(self.__dependent_variable)
                   all_atrributes.append(attributes)

               for columns in all_atrributes:
                    new_data_frame = self.__data_frame[columns]
                    values = new_data_frame.values
                    pandas2ri.activate()
                    multivariance = importr('multivariance')
                    # a = multivariance.multivariance(values)
                    b = multivariance.multivariance_test(x=values, type=self.__method,p_value_type = "resample")
                    p_value = b[1][0]
                    multi_json = dict()
                    multi_json["p"] = p_value
                    multi_json["independent_variable"] = columns[0]
                    multi_json["dependent_variable"] = self.__dependent_variable
                    if float(str(p_value)) <= float(self.__alpha):
                        multi_json["explain"] = "Reject null hypothesis: the variables are independent."
                    else:
                        multi_json["explain"] = "Accept null hypothesis: the variables are independent."
                    multivariance_json.append(multi_json)
            # 如果选择检验所有自变量和因变量之间的关系
            else:
                for index in range(len(self.__independent_variable)):
                    attribute = self.__independent_variable[index]
                    all_atrributes.append(attribute)
                all_atrributes.append(self.__dependent_variable)
                new_data_frame = self.__data_frame[all_atrributes]
                values = new_data_frame.values
                pandas2ri.activate()
                multivariance = importr('multivariance')
                b = multivariance.multivariance_test(x=values, type=self.__method,p_value_type = "resample")
                p_value = b[1][0]
                multi_json = dict()
                multi_json["p"] = p_value
                multi_json["independent_variable"] = self.__independent_variable
                multi_json["dependent_variable"] = self.__dependent_variable
                if float(p_value) <= float(self.__alpha):
                    multi_json["explain"] = "Reject null hypothesis: the variables are independent."
                else:
                    multi_json["explain"] = "Accept null hypothesis: the variables are independent."
                multivariance_json.append(multi_json)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "06_00_05"
            return output_map

        output_port_01 = DisplayEntity(json.dumps(multivariance_json, cls=NpEncoder))
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map
