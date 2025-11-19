#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ARIMATestCase.py
# @Author: linasun
# @Date  : 2020/6/8
# @Desc  : ARIMA时序数据回归实例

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
                            "filePath": "D:/h02.csv",
                            "segment": ",",
                            "firstRowNames": 1
                        },
                    "inputs":
                        {

                        }
                },
                {
                    "key": "3",
                    "type": "TimeSliding",
                    "name": "时序滑窗",
                    "loc": "-499.71875000000006 193.26562499999997",
                    "parameters": {
                        "look_back": 1,
                        "look_forward": 1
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
                    "key": "4",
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
                            "fromNodeId": "3",
                            "fromOutputId": "output_01"
                        }]
                    }
                },
                {
                    "key": "5",
                    "loc": "-2300 32",
                    "type": "ARIMA",
                    "name": "ARIMA自回归",
                    "processed": 0,
                    "parameters":
                        {
                            "percentage":0.05,
                            "p": 5,
                            "d": 1,
                            "q":1,
                            "type":"delay",
                            "method":"css-mle",
                            "Trend":"c",
                            "Solver":"lbfgs",
                            "Maxiter":500
                            # "tol":1e-8
                        },
                    "inputs":
                        {
                            "input_01": [{
                                "fromNodeId": "4",
                                "fromOutputId": "output_01"
                            }]
                        }
                },
                {
                    "key": "6",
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
                                "fromNodeId": "5",
                                "fromOutputId": "output_01"
                            }],
                            "input_02": [{
                                "fromNodeId": "4",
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
