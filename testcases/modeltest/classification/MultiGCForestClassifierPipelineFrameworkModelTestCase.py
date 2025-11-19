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
                            "filePath": "http://202.117.13.226:8082/MultiClassificationData.csv",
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
                            "featuresCol": ["Elevation", "Aspect", "Slope", "Horizontal_Distance_To_Hydrology",
                                            "Vertical_Distance_To_Hydrology", "Horizontal_Distance_To_Roadways",
                                            "Hillshade_9am", "Hillshade_Noon", "Hillshade_3pm",
                                            "Horizontal_Distance_To_Fire_Points", "Wilderness_Area1",
                                            "Wilderness_Area2", "Wilderness_Area3", "Wilderness_Area4", "Soil_Type1",
                                            "Soil_Type2", "Soil_Type3", "Soil_Type4", "Soil_Type5", "Soil_Type6",
                                            "Soil_Type7", "Soil_Type8", "Soil_Type9", "Soil_Type10", "Soil_Type11",
                                            "Soil_Type12", "Soil_Type13", "Soil_Type14", "Soil_Type15", "Soil_Type16",
                                            "Soil_Type17", "Soil_Type18", "Soil_Type19", "Soil_Type20", "Soil_Type21",
                                            "Soil_Type22", "Soil_Type23", "Soil_Type24", "Soil_Type25", "Soil_Type26",
                                            "Soil_Type27", "Soil_Type28", "Soil_Type29", "Soil_Type30", "Soil_Type31",
                                            "Soil_Type32", "Soil_Type33", "Soil_Type34", "Soil_Type35", "Soil_Type36",
                                            "Soil_Type37", "Soil_Type38", "Soil_Type39", "Soil_Type40"],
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
                    "type": "MultiGCForestClassifier",
                    "name": "多分类GCForst",
                    "processed": 0,
                    "parameters":
                        {
                            "random_state" : 0,
                            "max_layers":10,
                            "early_stopping_rounds":3,
                            "n_classes":7,
                            "estimators":[
                                {"n_folds": 5, "type": "XGBClassifier", "n_estimators": 10, "max_depth": 5,
                                     "objective": "multi:softprob", "silent": True, "nthread": -1, "learning_rate": 0.1},
                                {"n_folds": 5, "type": "RandomForestClassifier", "n_estimators": 10, "max_depth": None, "n_jobs": -1}
                                ]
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
