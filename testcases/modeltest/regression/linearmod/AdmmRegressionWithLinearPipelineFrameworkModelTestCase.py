#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : AdmmRegressionWithLinearPipelineFrameworkModelTestCase.py
# @Author: linasun
# @Date  : 2020/5/23
# @Desc  : Admm线性回归方法测试实例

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
                            "filePath": "http://202.117.13.226:8082/RegressionData.csv",
                            "segment": ",",
                            "firstRowNames": 1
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
                    "parameters":
                        {
                            "catFeaturesCol": [],
                            "featuresCol": ["1stFlrSF",
                                            "2ndFlrSF",
                                            "3SsnPorch",
                                            "Alley",
                                            "BedroomAbvGr",
                                            "BsmtCond",
                                            "BsmtExposure"],
                            "labelCol": ["label"]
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
                    "parameters":

                        {
                            "test_size": 0.2,
                            "random_state": 21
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
                    "type": "AdmmLinearRegression",
                    "name": "Admm求解的正则化线性回归",
                    "processed": 0,
                    "parameters":
                        {
                            "maxIter": 100,
                            "tolerance": 1e-10,
                            "step": 1,
                            "lamb": 0.9,
                            "beta": 0.1,
                            "key":"ElasticNet",
                            "alpha": 1.0,
                        },
                    "inputs":
                        {
                            "input_01": [{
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
