#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ExpandKMeansClusterPipelineFrameworkModelTestCase.py
# @Author: huan_liu
# @Date  : 2019/7/26
# @Desc  :   ExpandKMeansCluster测试实例，以model_type = ‘KPrototypes’为例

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
                            "catFeaturesCol": [0],
                            "featuresCol": ["Gender","Age", "Annual Income (k$)", "Spending Score (1-100)"],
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
                    "type": "ExpandKMeansCluster",
                    "name": "广义KMeans聚类",
                    "processed": 0,
                    "parameters":
                        {
                            "n_clusters": 4,
                            "n_init": 10,
                            "max_iter": 300,
                            "model_type": "KPrototypes",
                            "init": "Cao",
                            "cat_dissim": "matching_dissim",
                            "num_dissim":"euclidean_dissim",
                            "gamma":-1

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

    # 测试主程序


def __main__():
    RedisInstance("202.117.13.226", 6379)
    pipeline_framework_test()

    # 执行程序


__main__()