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
  "projectId": "345351b8-e1c4-4845-ae12-9aaeeff4904c",
   "taskId":  "44bc5acd-6001-4522-9c73-8d02952e5ec4",
   "pipeItems":  [
    {
      "key":  "5056ACE2C947531DCC6E",
       "type":  "ReadCSV",
       "name":  "\u8bfb\u53d6CSV",
       "loc":  "-483.8006286621099 -3.3455958604815805",
       "parameters":  {
        "filePath":  "http://202.117.13.226:8082/BinaryClassificationData.csv",
         "segment":  ",",
         "firstRowNames":  "1"
      },
       "processed":  0,
       "inputs":  {

      }
    },
     {
      "key":  "6CCE8FCABF70EC452F50",
       "type":  "PropertyRoleSetting",
       "name":  "\u5c5e\u6027\u8bbe\u7f6e",
       "loc":  "-404.8893890380862 -104.63954813480412",
       "parameters":  {
        "catFeaturesCol":  [1,2,3,4,6,7,8,10,15],
         "featuresCol":  [
          "age",
           "job",
           "marital",
           "education",
           "default",
           "balance",
           "housing",
           "loan",
           "contact",
           "day",
           "month",
           "duration",
           "campaign",
           "pdays",
           "previous",
           "poutcome"
        ],
         "labelCol":  [
          "label"
        ]
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "5056ACE2C947531DCC6E",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "5C9E41FE984ACCAA257A",
       "type":  "DataSplit",
       "name":  "\u6570\u636e\u62c6\u5206",
       "loc":  "-331.4950027465819 -6.514670658111918",
       "parameters":  {
        "random_state":  "123456",
         "test_size":  0.2
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "6CCE8FCABF70EC452F50",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "4C985E84B6DD26CD504B",
       "type":  "Prediction",
       "name":  "\u6570\u636e\u9884\u6d4b",
       "loc":  "194.56123352050784 80.8499908447266",
       "parameters":  {
        "keep_original_column":  "1",
         "predict_label_name":  "predict_label",
         "predict_proba_name":  "predict_proba"
      },
       "processed":  0,
       "inputs":  {
        "input_02":  {
          "fromNodeId":  "5C9E41FE984ACCAA257A",
           "fromOutputId":  "output_02"
        },
         "input_01":  {
          "fromNodeId":  "C13C1DB1FBAF14DAD209",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "F69BE8DCD6F7154E27FC",
       "type":  "BinaryClassifierEvaluation",
       "name":  "\u4e8c\u5206\u7c7b\u8bc4\u4f30",
       "loc":  "348.96499252319353 82.36551907062507",
       "parameters":  {
        "original_label_name":  "label",
         "predict_label_name":  "predict_label",
         "predict_proba_name":  "predict_proba",
         "positive_label_value":  "1"
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "4C985E84B6DD26CD504B",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "E434CDDCE8549BFEDC53",
       "type":  "BinaryRandomForestClassifier",
       "name":  "\u4e8c\u5206\u7c7b\u968f\u673a\u68ee\u6797",
       "loc":  "-63.141227722167514 -144.23895030021575",
       "parameters":  {
        "n_estimators":  "10",
         "criterion":  "gini",
         "oob_score":  "0",
         "bootstrap":  "0",
         "train":  "0",
         "max_depth":  -1,
         "min_samples_split":  2,
         "min_samples_leaf":  1,
         "min_impurity_decrease":  0,
         "min_impurity_split":  1e-07
      },
       "processed":  0,
       "inputs":  {

      }
    },
     {
      "key":  "587468CB682E7AD04FD4",
       "type":  "DataConvertKFlodCrossValidate",
       "name":  "\u4ea4\u53c9\u9a8c\u8bc1\u8bbe\u7f6e",
       "loc":  "-75.8125 -55.350006103515625",
       "parameters":  {
        "k_state":  1,
         "K":  5,
         "scoring":  [
          "accuracy"
        ]
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "5C9E41FE984ACCAA257A",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "C13C1DB1FBAF14DAD209",
       "type":  "ModelTrain",
       "name":  "\u6a21\u578b\u8bad\u7ec3",
       "loc":  "63.76968193054188 -87.48702063560515",
       "parameters":  {
        "modelName":  "CatBoost",
         "modelType":  "\u4e8c\u5206\u7c7b",
         "DataName":  "TestData.csv",
         "trainMode":  "K\u6298\u4ea4\u53c9\u9a8c\u8bc1"
      },
       "processed":  0,
       "inputs":  {
        "input_02":  {
          "fromNodeId":  "587468CB682E7AD04FD4",
           "fromOutputId":  "output_01"
        },
         "input_01":  {
          "fromNodeId":  "E434CDDCE8549BFEDC53",
           "fromOutputId":  "output_01"
        }
      }
    }
  ],
   "executionId":  "F38C860F756C0C66BCA4797740BA153F83EABC572C6C346CAC114A030E95DB02",
   "sleepTime":  1
}
    run_pipeline(pipeline_json)

    # 测试主程序


def __main__():
    RedisInstance("202.117.13.226", 6379)
    pipeline_framework_test()

__main__()
