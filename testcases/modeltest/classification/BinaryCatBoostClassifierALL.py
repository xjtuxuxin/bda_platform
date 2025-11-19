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
  "projectId": "1bd1a5c3-90cc-4966-b7db-24deb24e0cca",
   "taskId":  "6a6ec110-9467-4b68-b2de-96b4c5546c63",
   "pipeItems":  [
    {
      "key":  "5056ACE2C947531DCC6E",
       "type":  "ReadCSV",
       "name":  "\u8bfb\u53d6CSV",
       "loc":  "-459.3874969482424 -2.3455958604815805",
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
       "loc":  "-337.6499938964846 1.3604518651958841",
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
       "loc":  "-217.66873931884754 2.4853293418880824",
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
      "key":  "D6B92816735697C15391",
       "type":  "Prediction",
       "name":  "\u6570\u636e\u9884\u6d4b",
       "loc":  "179.86406517028792 -52.83233990669271",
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
          "fromNodeId":  "BA8B2F70B316C161809E",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "C28A48AB4AAB86E67F0E",
       "type":  "BinaryClassifierEvaluation",
       "name":  "\u4e8c\u5206\u7c7b\u8bc4\u4f30",
       "loc":  "330.8828105926514 -54.78928744792957",
       "parameters":  {
        "original_label_name":  "label",
         "predict_label_name":  "predict_label",
         "predict_proba_name":  "predict_proba",
         "positive_label_value":  "1"
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "D6B92816735697C15391",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "DAB62D950335D55EDF58",
       "type":  "DataConvertKFlodCrossValidate",
       "name":  "K\u6298\u4ea4\u53c9\u9a8c\u8bc1",
       "loc":  "-88.61250305175781 -58.99520263671877",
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
      "key":  "BA8B2F70B316C161809E",
       "type":  "ModelTrain",
       "name":  "\u6a21\u578b\u8bad\u7ec3",
       "loc":  "48.39686965942383 -111.35000610351562",
       "parameters":  {
        "modelName":  "CatBoost",
         "modelType":  "\u4e8c\u5206\u7c7b",
         "DataName":  "TestData.csv",
         "trainMode":  "K\u6298\u4ea4\u53c9\u9a8c\u8bc1"
      },
       "processed":  0,
       "inputs":  {
        "input_02":  {
          "fromNodeId":  "DAB62D950335D55EDF58",
           "fromOutputId":  "output_01"
        },
         "input_01":  {
          "fromNodeId":  "F5334D9927A63C77E71E",
           "fromOutputId":  "output_01"
        }
      }
    },
     {
      "key":  "F5334D9927A63C77E71E",
       "type":  "BinaryCatBoostClassifier",
       "name":  "\u4e8c\u5206\u7c7bCatBoost",
       "loc":  "-93.64062118530273 -164.36551907062517",
       "parameters":  {
        "loss_function":  "Logloss",
         "eval_metric":  "Logloss",
         "bootstrap_type":  "Bayesian",
         "leaf_estimation_method":  "Gradient",
         "iterations":  "10",
         "learning_rate":  0.03,
         "train":  "0",
         "depth":  6,
         "min_data_in_leaf":  1,
         "max_leaves":  31,
         "l2_leaf_reg":  3
      },
       "processed":  0,
       "inputs":  {

      }
    },
     {
      "key":  "2D2C0B454F471026377A",
       "type":  "BinaryCatBoostClassifier",
       "name":  "\u4e8c\u5206\u7c7bCatBoost",
       "loc":  "-85.61250305175781 60.84999084472656",
       "parameters":  {
        "loss_function":  "Logloss",
         "eval_metric":  "Logloss",
         "bootstrap_type":  "Bayesian",
         "leaf_estimation_method":  "Gradient",
         "iterations":  "10",
         "learning_rate":  0.03,
         "train":  "0",
         "depth":  6,
         "min_data_in_leaf":  1,
         "max_leaves":  31,
         "l2_leaf_reg":  3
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
      "key":  "4C985E84B6DD26CD504B",
       "type":  "Prediction",
       "name":  "\u6570\u636e\u9884\u6d4b",
       "loc":  "176.3874969482422 74.84999084472656",
       "parameters":  {
        "keep_original_column":  "1",
         "predict_label_name":  "predict_label",
         "predict_proba_name":  "predict_proba"
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "2D2C0B454F471026377A",
           "fromOutputId":  "output_01"
        },
         "input_02":  {
          "fromNodeId":  "5C9E41FE984ACCAA257A",
           "fromOutputId":  "output_02"
        }
      }
    },
     {
      "key":  "F69BE8DCD6F7154E27FC",
       "type":  "BinaryClassifierEvaluation",
       "name":  "\u4e8c\u5206\u7c7b\u8bc4\u4f30",
       "loc":  "334.3781242370608 73.36551907062511",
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
    }
  ],
   "executionId":  "1E35A8771E4FC605728BEBFF779B636F05C45C78256CEC97AF34B14EDB3F54EB",
   "sleepTime":  1
}
    run_pipeline(pipeline_json)

    # 测试主程序


def __main__():
    RedisInstance("202.117.13.226", 6379)
    pipeline_framework_test()

__main__()
