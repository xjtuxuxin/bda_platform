#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : RsBartRegressionPipelineFrameworkModelTestCase.py
# @Author: linasun
# @Date  : 2020/9/22
# @Desc  : RsBart回归方法测试实例

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def pipeline_framework_test():

    pipeline_json = {

        "projectId": "e37c5aa5-1ba4-4d92-8a6c-72caeba6e1d2",
        "taskId": "b86aaad6-a149-4f64-88de-4b8c38dd1e1a",
        "pipeItems":
            [
                {
                    "key": "1",
                    "type": "ReadCSV",
                    "name": "访问CSV",
                    "loc": "-890 32",
                    "processed": 0,
                    "needProcess":1,
                    "parameters":
                        {
                            "filePath": "E:/data/test3.csv",
                            "segment": ",",
                            "firstRowNames": 0
                        },
                    "inputs":
                        {

                        }
                },
                {
                    "key": "2",
                    "type": "PropertyRoleSetting",
                    "name": "属性设置",
                    "loc": "-1500 32",
                    "processed": 0,
                    "needProcess": 1,
                    "parameters":
                        {
                            "catFeaturesCol": [],
                            "featuresCol": ["c1",
                                            "c2",
                                            "c3",
                                            "c4",
                                            "c5",
                                            "c6",
                                            "c7"],
                            "labelCol": ["c8"]
                        },
                    "inputs":
                        {
                            "input_01": [{
                                "fromNodeId": "1",
                                "fromOutputId": "output_01"
                            }]
                        }
                },
                {
                    "key": "3",
                    "type": "DataSplit",
                    "name": "数据划分",
                    "loc": "-2000 32",
                    "processed": 0,
                    "needProcess": 1,
                    "parameters":

                        {
                            "test_size": 0.2,
                            "random_state": 234
                        },
                    "inputs":
                        {
                            "input_01": [{
                                "fromNodeId": "2",
                                "fromOutputId": "output_01"
                            }]
                        }
                },
                {
                    "key": "4",
                    "loc": "-2300 32",
                    "type": "RsBartRegression",
                    "name": "RsBart回归",
                    "processed": 0,
                    "needProcess": 1,
                    "parameters":
                        {
                            "B": 2,
                            "r":0.5,
                            "numtree":50,
                            "numburn":250,
                            "numiterafterburn":100,
                            "alpha":0.95,
                            "beta":2,
                            "k":2,
                            "q":0.9,
                            "nu":3

                        },
                    "inputs":
                        {
                            "input_01": [{
                                "fromNodeId": "3",
                                "fromOutputId": "output_02"
                            }]
                        }
                },

                # {
                #     "key": "93221B23B61F3797D0CAAA72ADE37A41",
                #     "type": "Prediction",
                #     "name": "\xe6\x95\xb0\xe6\x8d\xae\xe9\xa2\x84\xe6\xb5\x8b",
                #     "loc": "63.92500305175781 -3.0999984741210938",
                #     "parameters": {
                #         "keep_original_column": 1,
                #         "predict_result_name": "predict_result",
                #         "predict_proba_name": "predict_proba"
                #     },
                #     "processed": 0,
                #     "needProcess": 1,
                #     "inputs": {
                #         "input_01": [
                #             {
                #                 "fromNodeId": "4",
                #                 "fromOutputId": "output_01"
                #             }
                #         ],
                #         "input_02": [
                #             {
                #                 "fromNodeId": "3",
                #                 "fromOutputId": "output_02"
                #             }
                #         ]
                #     }
                # },
                {
            "key": "6A72EE06818FC4A285D9FDE9A5BCDBB9",
            "type": "Prediction",
            "name": "数据预测",
            "loc": "161.92500305175778 -17.900001525878906",
            "parameters": {
            "keep_original_column": 1,
            "predict_result_name": "predict_result",
            "predict_proba_name": "predict_proba"
            },
            "needProcess": 1,
            "processed": 0,
           "inputs": {
            "input_01": [
           {
            "fromNodeId": "4",
            "fromOutputId": "output_01"
            }
            ],
            "input_02": [
            {
            "fromNodeId": "3",
            "fromOutputId": "output_02"
            }
            ]
            }
    },

                {
    "key": "38FE2D6D18683BB54042A0C5693EB317",
    "type": "RegressionEvaluation",
    "name": "回归评估",
    "loc": "380.33751678466797 -10.100006103515625",
    "parameters": {
    "original_score_name": "c8",
    "predict_result_name": "predict_result"
    },
    "needProcess": 1,
    "processed": 0,
    "inputs": {
    "input_01": [
    {
    "fromNodeId": "6A72EE06818FC4A285D9FDE9A5BCDBB9",
    "fromOutputId": "output_01"
    }
    ]
    }
    },



            ],
        "sleepTime": 1
    }

    run_pipeline(pipeline_json)

    # 测试主程序


def __main__():
    RedisInstance("202.117.13.226", 6379)
    pipeline_framework_test()

    # 执行程序


__main__()
