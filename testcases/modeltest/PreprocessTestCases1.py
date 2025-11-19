#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryCatBoostClssifierPredictionPipelineTestCases.py
# @Author: huan_liu
# @Date  : 2019/9/28
# @Desc  : 类别特征编码测试用例

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def pipeline_framework_test():
    pipeline_json = {
    "projectId":"Binary_Classifier_Demo_ProjectID",
    "taskId":"Test2",
    "pipeItems":[
        {
            "key":"6E7AFA90062F55A94167",
            "type":"ReadCSV",
            "name":"读取CSV",
            "loc":"-456.1000061035156 -78.4023376464844",
            "parameters":{
                "filePath":"http://127.0.0.1:8082/ff908178-ee77-4acd-9f07-7e0284d7d861.csv",
                "segment":",",
                "firstRowNames":"1"
            },
            "processed":0,
            "inputs":{

            }
        },
        {
            "key":"12B00EE13F67A27856B3",
            "type":"PropertyRoleSetting",
            "name":"属性设置",
            "loc":"-185.10000610351562 -64.70466918945317",
            "parameters":{
                "catFeaturesCol":[
                    0,
                    1,
                    2,
                    3,
                    4,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    20,
                    21
                ],
                "featuresCol":[
                    "customerID",
                    "gender",
                    "SeniorCitizen",
                    "Partner",
                    "Dependents",
                    "tenure",
                    "PhoneService",
                    "MultipleLines",
                    "InternetService",
                    "OnlineSecurity",
                    "OnlineBackup",
                    "DeviceProtection",
                    "TechSupport",
                    "StreamingTV",
                    "StreamingMovies",
                    "Contract",
                    "PaperlessBilling",
                    "PaymentMethod",
                    "MonthlyCharges",
                    "TotalCharges",
                    "tenure_group"
                ],
                "labelCol":[
                    "Churn"
                ]
            },
            "processed":0,
            "inputs":{
                "input_01":{
                    "fromNodeId":"B3B89DF21CC97CBBF8F1",
                    "fromOutputId":"output_01"
                }
            }
        },
        {
            "key":"096834C1ABB70773E9D9",
            "type":"BinaryLightGBMClassifier",
            "name":"二分类LightGBM",
            "loc":"118.89999389648438 -46.600006103515625",
            "parameters":{
                "objective":"binary",
                "boosting_type":"gbdt",
                "eval_metric":"binary_logloss",
                "learning_rate":0.1,
                "n_estimators":100,
                "min_split_gain":0,
                "max_depth":-1,
                "min_child_samples":20,
                "num_leaves":31,
                "reg_alpha":0,
                "reg_lambda":0,
                "val":1
            },
            "processed":0,
            "inputs":{
                "input_01":{
                    "fromNodeId":"F536C9483356A615F4D1",
                    "fromOutputId":"output_01"
                }
            }
        },
        {
            "key":"B3B89DF21CC97CBBF8F1",
            "type":"AttributeSelect",
            "name":"属性选择",
            "loc":"-325.1000061035156 -89.4023376464844",
            "parameters":[
                {
                    "name":"gender",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"SeniorCitizen",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"Partner",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"Dependents",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"tenure",
                    "type":"INT",
                    "attribute":0
                },
                {
                    "name":"PhoneService",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"MultipleLines",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"InternetService",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"OnlineSecurity",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"OnlineBackup",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"DeviceProtection",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"TechSupport",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"StreamingTV",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"StreamingMovies",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"Contract",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"PaperlessBilling",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"PaymentMethod",
                    "type":"STRING",
                    "attribute":0
                },
                {
                    "name":"MonthlyCharges",
                    "type":"FLOAT",
                    "attribute":0
                },
                {
                    "name":"TotalCharges",
                    "type":"FLOAT",
                    "attribute":0
                },
                {
                    "name":"Churn",
                    "type":"STRING",
                    "attribute":1
                },
                {
                    "name":"tenure_group",
                    "type":"STRING",
                    "attribute":0
                }
            ],
            "processed":0,
            "inputs":{
                "input_01":{
                    "fromNodeId":"6E7AFA90062F55A94167",
                    "fromOutputId":"output_01"
                }
            }
        },
        {
            "key":"F536C9483356A615F4D1",
            "type":"CategoryEncoder",
            "name":"类别特征编码",
            "loc":"-61.100006103515625 -70.60000610351562",
            "parameters":{
                "LabelEncoderCol": ["gender", "SeniorCitizen", "Partner", "Dependents", "PhoneService",
                                    "OnlineSecurity", "OnlineBackup", "DeviceProtection", "TechSupport",
                                    "StreamingTV", "StreamingMovies", "PaperlessBilling", "Churn"],
                "OneHotEncoderCol": ["MultipleLines", "InternetService", "Contract", "PaymentMethod", "tenure_group"]
            },
            "processed":0,
            "inputs":{
                "input_01":{
                    "fromNodeId":"12B00EE13F67A27856B3",
                    "fromOutputId":"output_01"
                }
            }
        }
    ],
    "executionId":"46289628EEB62BFAF6BF52B3459C72CEABB465EB60863C0F5ED251B2C79617B8",
    "sleepTime":1
}
    run_pipeline(pipeline_json)


# 执行程序
if __name__ == '__main__':
    RedisInstance("202.117.13.226", 6379)
    pipeline_framework_test()
    # regression_rf_evaluation_pipeline_test()
    # regression_lightgbm_evaluation_pipeline_test()
