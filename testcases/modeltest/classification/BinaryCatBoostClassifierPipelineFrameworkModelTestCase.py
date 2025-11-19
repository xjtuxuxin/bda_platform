#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryCatBoostClassifierPipelineFrameworkModelTestCase.py
# @Author: huan_liu
# @Date  : 2019/7/4
# @Desc  : 测试从数据中读取后训练模型的pipline

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def pipeline_framework_test():
    pipeline_json = {
        "projectId": "e37c5aa5-1ba4-4d92-8a6c-72caeba6e1d3",
        "taskId": "b86aaad6-a149-4f64-88de-4b8c38dd1c1a",
        "executionId": "46289628EEB62BFAF6BF52B3459C72CEABB4655B60863C0F5ED251B2C79617B8",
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
                            "filePath": "http://202.117.13.226:8082/BinaryClassificationData.csv",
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
                            "catFeaturesCol": [1, 2, 3, 4, 6, 7, 8, 10, 15],
                            "featuresCol": ["age", "job", "marital", "education", "default", "balance", "housing",
                                            "loan", "contact", "day", "month", "duration", "campaign", "pdays",
                                            "previous", "poutcome"],
                            "labelCol": ["label"]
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
                    "type": "BinaryCatBoostClassifier",
                    "name": "二分类CatBoost",
                    "processed": 0,
                    "parameters":
                        {
                            "loss_function": "Logloss",
                            "eval_metric": "Logloss",
                            "bootstrap_type": "Bayesian",
                            "leaf_estimation_method": "Gradient",
                            "iterations": 5,
                            "learning_rate": 0.03,
                            "depth": 6,
                            "min_data_in_leaf": 1,
                            "max_leaves": 31,
                            "l2_leaf_reg": 3.0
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

__main__()
