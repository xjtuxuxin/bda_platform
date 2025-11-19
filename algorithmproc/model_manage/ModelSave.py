#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ModelSave
# @Author: yuegd
# @Date  : 2019/7/12
# @Desc  : 保存模型


import os
import requests
from urllib3 import encode_multipart_formdata
import lightgbm
from sklearn.externals import joblib
from common.ConstVariables import *
from dataprocentity.ModelSaveEntity import *


class ModelSave:

    def __init__(self, parameter, predict_model_entity):
        # private：模型自带存储格式；pmml：PMML存储格式，从parameter获取
        self.__save_type = "private"
        self.__model = predict_model_entity.model
        self.__model_type = predict_model_entity.model_type
        self.__model_name = predict_model_entity.model_name

        self.__model_upload_uri = parameter['modelUpload']
        self.__model_param_name = parameter['modelName']
        self.__model_param_desc = parameter['modelDesc']

    def algorithm_process(self):
        output_map = dict()

        # 定义模型保存的路径
        model_save_path = os.path.join(TEMP_MODEL_SAVE_PATH, self.__model_name)
        if self.__save_type == "private":
            # if isinstance(self.__model, cb.CatBoostClassifier):
            #     self.__model.save_model(self.__save_path)  # there is something error for catboost save model
            # if isinstance(self.__model, xgboost.XGBModel):
            #     self.__model.save_model(self.__save_path)
            if isinstance(self.__model, lightgbm.LGBMModel):
                self.__model.booster_.save_model(TEMP_MODEL_SAVE_PATH)
            else:
                with open(model_save_path, 'wb') as modelFile:
                    joblib.dump(self.__model, modelFile)

            # 上传文件
            data_upload = {'file': (self.__model_name, open(model_save_path, 'rb').read()), 'modelName':self.__model_param_name}
            encode_data = encode_multipart_formdata(data_upload)
            response = requests.post(self.__model_upload_uri, headers={'Content-Type': encode_data[1]}, data=encode_data[0]).json()

            # 返回的code和生成的modeluri
            response_code = response['code']
            response_model_uri = response['data']
            # 文件访问类型是否正确
            if response_code == 0:
                output_map[ALGORITHM_EXECUTE_RESULT] = 0
                output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "04_00_02"
                return output_map

            # 返回数据
            output_port_01 = ModelSaveEntity(self.__model_param_name, self.__model_param_desc, self.__model_type, response_model_uri)
            output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
            return output_map
        elif self.__save_type == "pmml":
            output_map[OUTPUT_PORT_PREFIX + "01"] = ""
            output_map[ALGORITHM_EXECUTE_RESULT] = 1
            return output_map
