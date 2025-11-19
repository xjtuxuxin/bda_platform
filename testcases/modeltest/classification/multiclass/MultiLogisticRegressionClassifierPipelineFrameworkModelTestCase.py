#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : MultiLogisticRegressionClassifierPipelineFrameworkModelTestCase.py
# @Author: huan_liu
# @Date  : 2019/7/31
# @Desc  : 测试从数据中读取后训练MultiLogisticRegressionClassifier模型的pipline,以penalty_type = ‘elasticnet’为例

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def pipeline_framework_test():
    pipeline_json = {
  "projectId": "lh20190920_CLASSFICATION",
   "taskId":  "lh20190920_CLASSFICATION",
   "pipeItems":  [
    {
      "key":  "3134F3D6296D16311C10",
       "type":  "ReadCSV",
       "name":  "\u8bfb\u53d6CSV",
       "loc":  "-513.0500030517578 -45.600006103515625",
       "parameters":  {
        "filePath":  "http://202.117.13.226:8082/MultiClassificationData.csv",
         "segment":  ",",
         "firstRowNames":  "1"
      },
       "processed":  0,
       "inputs":  {

      }
    },
     {
      "key":  "5575F7C1243C32A41BC1",
       "type":  "PropertyRoleSetting",
       "name":  "\u5c5e\u6027\u8bbe\u7f6e",
       "loc":  "-307.05000305175776 -6.600006103515639",
       "parameters":  {
        "catFeaturesCol":  [],
         "featuresCol":  [
          "Elevation",
           "Aspect",
           "Slope",
           "Horizontal_Distance_To_Hydrology",
           "Vertical_Distance_To_Hydrology",
           "Horizontal_Distance_To_Roadways",
           "Hillshade_9am",
           "Hillshade_Noon",
           "Hillshade_3pm",
           "Horizontal_Distance_To_Fire_Points",
           "Wilderness_Area1",
           "Wilderness_Area2",
           "Wilderness_Area3",
           "Wilderness_Area4",
           "Soil_Type1",
           "Soil_Type2",
           "Soil_Type3",
           "Soil_Type4",
           "Soil_Type5",
           "Soil_Type6",
           "Soil_Type7",
           "Soil_Type8",
           "Soil_Type9",
           "Soil_Type10",
           "Soil_Type11",
           "Soil_Type12",
           "Soil_Type13",
           "Soil_Type14",
           "Soil_Type15",
           "Soil_Type16",
           "Soil_Type17",
           "Soil_Type18",
           "Soil_Type19",
           "Soil_Type20",
           "Soil_Type21",
           "Soil_Type22",
           "Soil_Type23",
           "Soil_Type24",
           "Soil_Type25",
           "Soil_Type26",
           "Soil_Type27",
           "Soil_Type28",
           "Soil_Type29",
           "Soil_Type30",
           "Soil_Type31",
           "Soil_Type32",
           "Soil_Type33",
           "Soil_Type34",
           "Soil_Type35",
           "Soil_Type36",
           "Soil_Type37",
           "Soil_Type38",
           "Soil_Type39",
           "Soil_Type40"
        ],
         "labelCol":  [
          "label"
        ]
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "3134F3D6296D16311C10",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "72DDEB7EAE3B53757465",
       "type":  "MultiLogisticRegressionClassifier",
       "name":  "\u591a\u5206\u7c7b\u903b\u8f91\u56de\u5f52",
       "loc":  "-108.37500762939453 -35.823841524124134",
       "parameters":  {
        "fit_intercept":  "1",
         "max_iter":  100,
         "penalty_type":  "elasticnet",
         "l1_ratio":  0.5,
         "reg":  1,
         "solver":  "saga"
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "5575F7C1243C32A41BC1",
           "fromOutputId":  "output_01"
        }
      }
    }
  ],
   "sleepTime":  2
}
    run_pipeline(pipeline_json)

    # 测试主程序


def __main__():
    RedisInstance("202.117.13.226", 6379)
    pipeline_framework_test()

    # 执行程序


__main__()