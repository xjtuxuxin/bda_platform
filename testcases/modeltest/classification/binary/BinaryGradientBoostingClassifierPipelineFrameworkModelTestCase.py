#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryGradientBoostingClassifierPipelineFrameworkModelTestCase.py
# @Author: huan_liu
# @Date  : 2019/8/2
# @Desc  : 二分类GDBT测试实例


from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def pipeline_framework_test():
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
                            "filePath": "http://202.117.13.226:8082/BinaryClassificationOneHotData.csv",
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
                            "featuresCol": ["age", "balance", "day", "duration", "campaign", "pdays", "previous",
                                            "job_admin.", "job_blue-collar", "job_entrepreneur", "job_housemaid",
                                            "job_management", "job_retired", "job_self-employed", "job_services",
                                            "job_student", "job_technician", "job_unemployed", "job_unknown",
                                            "marital_divorced", "marital_married", "marital_single",
                                            "education_primary", "education_secondary", "education_tertiary",
                                            "education_unknown", "default_no", "default_yes", "housing_no",
                                            "housing_yes", "loan_no", "loan_yes", "contact_cellular",
                                            "contact_telephone", "contact_unknown", "month_apr", "month_aug",
                                            "month_dec", "month_feb", "month_jan", "month_jul", "month_jun",
                                            "month_mar", "month_may", "month_nov", "month_oct", "month_sep",
                                            "poutcome_failure", "poutcome_other", "poutcome_success",
                                            "poutcome_unknown"],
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
                                "fromOutputId": "output_02"
                            }
                        }
                },
                {
                    "key": "4",
                    "loc": "-2300 32",
                    "type": "BinaryGradientBoostingClassifier",
                    "name": "二分类GBDT",
                    "processed": 0,
                    "parameters":
                        {
                            "loss": "deviance",
                            "learning_rate": 0.1,
                            "criterion": "friedman_mse",
                            "n_estimators": 10,
                            "n_iter_no_change": -1,
                            "validation_fraction": 0.1,
                            "max_depth": 3,
                            "min_samples_split": 2,
                            "min_samples_leaf": 1,
                            "min_impurity_decrease": 0.0,
                            "min_impurity_split": 1e-7
                        },
                    "inputs":
                        {
                            "input_01": {
                                "fromNodeId": "3",
                                "fromOutputId": "output_02"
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
