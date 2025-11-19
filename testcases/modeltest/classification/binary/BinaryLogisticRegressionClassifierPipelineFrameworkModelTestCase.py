#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryLogisticRegressionClassifierPipelineFrameworkModelTestCase.py
# @Author: huan_liu
# @Date  : 2019/7/31
# @Desc  : 测试从数据中读取后训练BinaryLogisticRegressionClassifier模型的pipline,以penalty_type = ‘elasticnet’为例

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
        "filePath":  "http://202.117.13.226:8082/BinaryClassificationOneHotData.csv",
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
       "loc":  "-334.0500030517578 -22.600006103515625",
       "parameters":  {
        "catFeaturesCol":  [],
         "featuresCol":  [
          "age",
           "balance",
           "day",
           "duration",
           "campaign",
           "pdays",
           "previous",
           "job_admin.",
           "job_blue-collar",
           "job_entrepreneur",
           "job_housemaid",
           "job_management",
           "job_retired",
           "job_self-employed",
           "job_services",
           "job_student",
           "job_technician",
           "job_unemployed",
           "job_unknown",
           "marital_divorced",
           "marital_married",
           "marital_single",
           "education_primary",
           "education_secondary",
           "education_tertiary",
           "education_unknown",
           "default_no",
           "default_yes",
           "housing_no",
           "housing_yes",
           "loan_no",
           "loan_yes",
           "contact_cellular",
           "contact_telephone",
           "contact_unknown",
           "month_apr",
           "month_aug",
           "month_dec",
           "month_feb",
           "month_jan",
           "month_jul",
           "month_jun",
           "month_mar",
           "month_may",
           "month_nov",
           "month_oct",
           "month_sep",
           "poutcome_failure",
           "poutcome_other",
           "poutcome_success",
           "poutcome_unknown"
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
      "key":  "193636C88284AAE4233B",
       "type":  "BinaryLogisticRegressionClassifier",
       "name":  "\u4e8c\u5206\u7c7b\u903b\u8f91\u56de\u5f52",
       "loc":  "-106.60000610351562 -23.507179689407394",
       "parameters":  {
        "fit_intercept":  "1",
         "max_iter":  100,
         "penalty_type":  "none",
         "solver":  "lbfgs"
      },
       "processed":  0,
       "inputs":  {
        "input_01":  {
          "fromNodeId":  "5575F7C1243C32A41BC1",
           "fromOutputId":  "output_02"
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