#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryCatBoostClssifierPredictionPipelineTestCases.py
# @Author: huan_liu
# @Date  : 2019/9/28
# @Desc  : 列运算用例

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def pipeline_framework_test():
    pipeline_json = {
    "projectId": "e37c5aa5-1ba4-4d92-8a6c-72caeba6e1d2",
        "taskId": "b86aaad6-a149-4f64-88de-4b8c38dd1e1a",
        "executionId": "46289628EEB62BFAF6BF52B3459C72CEABB465EB60863C0F5ED251B2C79617B8",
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
                            "filePath": "http://202.117.13.226:8082/KMeansClusterData.csv",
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
                            "featuresCol": ["Age", "Annual Income (k$)", "Spending Score (1-100)"],
                            "labelCol": []
                        },
                    "inputs":
                        {
                            "input_01": {
                                "fromNodeId": "1",
                                "fromOutputId": "output_01"
                            }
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
                            "input_01": {
                                "fromNodeId": "2",
                                "fromOutputId": "output_01"
                            }
                        }
                },
                {
                    "key": "4",
                    "loc": "-2300 32",
                    "type": "ColumnOperation",
                    "name": "列操作",
                    "processed": 0,
                    "parameters":
                        {
                           "conditions":['ll = Age + Age','lll = Age / 2']
                        },
                    "inputs":
                        {
                            "input_01": {
                                "fromNodeId": "3",
                                "fromOutputId": "output_01"
                            }
                        }
                }
            ],
        "sleepTime": 1
}
    run_pipeline(pipeline_json)


# 执行程序
if __name__ == '__main__':
    RedisInstance("202.117.13.226", 6379)
    pipeline_framework_test()
    # regression_rf_evaluation_pipeline_test()
    # regression_lightgbm_evaluation_pipeline_test()
