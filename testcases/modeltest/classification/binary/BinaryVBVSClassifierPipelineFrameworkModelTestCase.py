#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryVBVSClassifierPipelineFrameworkModelTestCase.py
# @Author: sunlina
# @Date  : 2020/8/31
# @Desc  : 测试二分类算法VBVS

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def pipeline_framework_test():
    pipeline_json = {
        "projectId": "e53bf148-9d6e-4716-a64b-cd99b61c482f",
        "taskId": "39b15ae7-2f4f-4ea4-8dd7-6c29e4b6b8cb",
        "platform": 1,
        "pipeItems": [{
            "key": "CF960F8058B4ACF663358A6265DBBE0F",
            "type": "ReadTxt",
            "name": "访问CSV",
            "loc": "-542.0749969482422 -34.099998474121094",
            "parameters":
                {
                    "filePath": "E:/data/ringnorm.txt",
                    "tabSegment": 0,
                    "spaceSegment": 1,
                    "segment": "  ",
                    "firstRowNames": "0"
                },
            "processed": 0,
            "inputs": {}
        }, {
            "key": "31E80324BF504B463E07CC3558E33239",
            "type": "PropertyRoleSetting",
            "name": "属性设置",
            "loc": "-400.0749969482422 -28.099998474121094",
            "parameters": {
                "catFeaturesCol": [
                ],
                "featuresCol": [
                    'c1',
                    'c2',
                    'c3',
                    'c4',
                    'c5',
                    'c6',
                    'c7',
                    'c8',
                    'c9',
                    'c10',
                    'c11',
                    'c12',
                    'c13',
                    'c14',
                    'c15',
                    'c16',
                    'c17',
                    'c18',
                    'c19',
                    'c20'
                ],
                "labelCol": [
                    'c21'
                ]
            },
            "processed": 0,
            "inputs": {
                "input_01": [{
                    "fromNodeId": "CF960F8058B4ACF663358A6265DBBE0F",
                    "fromOutputId": "output_01"
                }]
            }
        }, {
            "key": "34E752963D6CFA3B575DD822E8474133",
            "type": "DataSplit",
            "name": "数据拆分",
            "loc": "-252.0749969482422 -3.0999984741210938",
            "parameters": {
                "random_state": "123456",
                "test_size": 0.2
            },
            "processed": 0,
            "inputs": {
                "input_01": [{
                    "fromNodeId": "31E80324BF504B463E07CC3558E33239",
                    "fromOutputId": "output_01"
                }]
            }
        }, {
            "key": "CA7DC48406E85AA18441CF1860EC9831",
            "type": "BinaryVBVSClassifier",
            "name": "二分类VBVS",
            "loc": "-88.07499694824219 -65.0999984741211",
            "parameters": {
                "nrho": 1,
                "rhomin": -10,
                "rhomax": 10,
                "optimal":'VBIC',
                "maxiter": 100,
                "tol": 1e-3

            },
            "processed": 0,
            "inputs": {
                "input_01": [{
                    "fromNodeId": "34E752963D6CFA3B575DD822E8474133",
                    "fromOutputId": "output_01"
                }]
            }
        },
            {
                "key": "93221B23B61F3797D0CAAA72ADE37A41",
                "type": "Prediction",
                "name": "数据预测",
                "loc": "63.92500305175781 -3.0999984741210938",
                "parameters": {
                    "keep_original_column": 1,
                    "predict_result_name": "predict_result",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_01": [{
                        "fromNodeId": "CA7DC48406E85AA18441CF1860EC9831",
                        "fromOutputId": "output_01"
                    }],
                    "input_02": [{
                        "fromNodeId": "34E752963D6CFA3B575DD822E8474133",
                        "fromOutputId": "output_02"
                    }]
                }
            },
            {
                "key": "1D15BBB82B409E74B55CDFA52EBC598C",
                "type": "BinaryClassifierEvaluation",
                "name": "二分类评估",
                "loc": "228.9250030517578 -3.0999984741210938",
                "parameters": {
                    "original_label_name": "c21",
                    "predict_result_name": "predict_result",
                    "predict_proba_name": "predict_proba",
                    "positive_label_value": 1
                },
                "processed": 0,
                "inputs": {
                    "input_01": [
                        {
                            "fromNodeId": "93221B23B61F3797D0CAAA72ADE37A41",
                            "fromOutputId": "output_01"
                        }
                    ]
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
