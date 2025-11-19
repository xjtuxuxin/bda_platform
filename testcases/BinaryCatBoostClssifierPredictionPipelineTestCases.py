#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryCatBoostClssifierPredictionPipelineTestCases.py
# @Author: huan_liu
# @Date  : 2019/7/18
# @Desc  : 二分类catboost模型评估测试用例

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def binary_catboost_evaluation_pipeline_test():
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
                            "featuresCol": ['age', 'job', 'marital', 'education', 'default', 'balance', 'housing',
                                            'loan', 'contact', 'day', 'month', 'duration', 'campaign', 'pdays',
                                            'previous', 'poutcome'],
                            "labelCol": ['label']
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
                                "fromOutputId": "output_02"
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
                            "iterations": 10,
                            "learning_rate": 0.03,
                            "depth": 6,
                            "min_data_in_leaf": 1,
                            "max_leaves": 31,
                            "l2_leaf_reg": 3.0,
                            "val": 0
                        },
                    "inputs":
                        {
                            "input_01": {
                                "fromNodeId": "3",
                                "fromOutputId": "output_02"
                            }
                        }
                },
                {
                    "key": "5",
                    "type": "Prediction",
                    "name": "预测",
                    "loc": "-2500 32",
                    "processed": 0,
                    "parameters":
                        {
                        },
                    "inputs":
                        {
                            "input_01": {
                                "fromNodeId": "4",
                                "fromOutputId": "output_01"
                            },
                            "input_02": {
                                "fromNodeId": "3",
                                "fromOutputId": "output_03"
                            },
                        }
                },
                {
                    "key": "6",
                    "type": "BinaryClassifierEvaluation",
                    "name": "二分类评估",
                    "loc": "-3000 32",
                    "processed": 0,
                    "parameters":
                        {
                        },
                    "inputs":
                        {
                            "input_01": {
                                "fromNodeId": "5",
                                "fromOutputId": "output_01"
                            }
                        }
                },
                {
                    "key": "7",
                    "type": "ModelSave",
                    "name": "模型保存",
                    "loc": "-2500 62",
                    "processed": 0,
                    "parameters":
                        {
                        },
                    "inputs":
                        {
                            "input_01": {
                                "fromNodeId": "4",
                                "fromOutputId": "output_01"
                            },
                        }
                }
            ],
        "sleepTime": 1
    }
    run_pipeline(pipeline_json)


# 执行程序
if __name__ == '__main__':
    RedisInstance("202.117.13.226", 6379)
    binary_catboost_evaluation_pipeline_test()
    # regression_rf_evaluation_pipeline_test()
    # regression_lightgbm_evaluation_pipeline_test()
