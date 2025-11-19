#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  :NonLinearFilterAutoRegressionTestCase.py
# @Author: linasun
# @Date  : 2020/6/3
# @Desc  : 非线性滤波自回归实例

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
                    "parameters":
                        {
                            "filePath": "D:/elec.csv",
                            "segment": ",",
                            "firstRowNames": 1
                        },
                    "inputs":
                        {

                        }
                },

                {
                    "key": "2",
                    "type": "PhaSpaRecon",
                    "name": "相空间重构",
                    "loc": "-499.71875000000006 193.26562499999997",
                    "parameters": {
                        "tau": 4,
                        "m": 5,
                        "p":5
                    },
                    "processed": 0,
                    "inputs": {
                        "input_01": [{
                            "fromNodeId": "1",
                            "fromOutputId": "output_01"
                        }]
                    }
                },

                {
                    "key": "3",
                    "type": "DataSplit",
                    "name": "数据拆分",
                    "loc": "-348.3015594482422 62.9710960388183",
                    "parameters": {
                        "random_state": "123456",
                        "test_size": 0.2
                    },
                    "processed": 0,
                    "inputs": {
                        "input_01": [{
                            "fromNodeId": "2",
                            "fromOutputId": "output_01"
                        }]
                    }
                },

                {
                    "key": "4",
                    "loc": "-2300 32",
                    "type": "NonLinearFilterAutoRegression",
                    "name": "非线性滤波自回归",
                    "processed": 0,
                    "parameters":
                        {

                            "tau":4,
                            "m":5,
                            "p": 5,
                            "key": "L1/2",



                        },
                    "inputs":
                        {
                            "input_01": [{
                                "fromNodeId": "3",
                                "fromOutputId": "output_01"
                            }]
                        }
                },
				{
                    "key": "5",
                    "loc": "-2300 32",
                    "type": "Prediction",
                    "name": "预测",
                    "processed": 0,
                    "parameters":
                        {
                            "keep_original_column": "1",
                            "predict_result_name": "predict_label",
                            "predict_proba_name": "predict_proba"
                        },
                    "inputs":
                        {
                            "input_01": [{
                                "fromNodeId": "4",
                                "fromOutputId": "output_01"
                            }],
                            "input_02": [{
                                "fromNodeId": "3",
                                "fromOutputId": "output_02"
                            }]
                        }
                }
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
