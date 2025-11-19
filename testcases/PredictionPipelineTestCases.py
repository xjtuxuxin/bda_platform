#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : BinaryCatBoostClssifierPredictionPipelineTestCases.py
# @Author:
# @Date  :
# @Desc  : 模型评估测试用例

from frameworks.PipleineFramework import *


# 测试整个pipeline框架
def binary_catboost_evaluation_pipeline_test():
    pipeline_json = {
        "projectId": "test",
        "taskId": "test",
        "executionId": "test",
        "pipeItems": [
            {
                "key": "BAA5D80E2DA9C06A45BE",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-594.2031249999999 -115.51695556640628",
                "parameters": {
                    "filePath": "http://202.117.13.226:8082/BinaryClassificationData.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {

                }
            },
            {
                "key": "1BCC4EB99BC9D6481F8D",
                "type": "BinaryCatBoostClassifier",
                "name": "\u4e8c\u5206\u7c7bCatBoost",
                "loc": "-160.796875 -172",
                "parameters": {
                    "loss_function": "Logloss",
                    "eval_metric": "Logloss",
                    "bootstrap_type": "Bayesian",
                    "leaf_estimation_method": "Gradient",
                    "iterations": 50,
                    "learning_rate": 0.03,
                    "val": 1,
                    "depth": 6,
                    "min_data_in_leaf": 1,
                    "max_leaves": 31,
                    "l2_leaf_reg": 3
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "F65B4B8A3595D2DC5ADF",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "4FD14EAC443CE92BC895",
                "type": "Prediction",
                "name": "\u9884\u6d4b",
                "loc": "25.703125 -70",
                "parameters": {
                    "keep_original_column": "1",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "1BCC4EB99BC9D6481F8D",
                        "fromOutputId": "output_01"
                    },
                    "input_02": {
                        "fromNodeId": "F65B4B8A3595D2DC5ADF",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "4A8837DC670A54919F63",
                "type": "BinaryClassifierEvaluation",
                "name": "\u4e8c\u5206\u7c7b\u8bc4\u4f30",
                "loc": "208.203125 -55",
                "parameters": {
                    "original_label_name": "label",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba",
                    "positive_label_value": "1"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "4FD14EAC443CE92BC895",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "F65B4B8A3595D2DC5ADF",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-409.09375 -115.24152221679685",
                "parameters": {
                    "catFeaturesCol": [1, 2, 3, 4, 6, 7, 8, 10, 15],
                    "featuresCol": [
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
                    "labelCol": [
                        "label"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "BAA5D80E2DA9C06A45BE",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "sleepTime": 5
    }
    run_pipeline(pipeline_json)


def binary_catboost_evaluation_pipeline_test_iris():
    pipeline_json = {
        "projectId": "test",
        "taskId": "test",
        "executionId": "test",
        "pipeItems": [
            {
                "key": "6352D047A4E7E36B4E60",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-619.6875 -51",
                "parameters": {
                    "filePath": "http://202.117.13.226:8085/55fd203c-9209-48d3-8445-b7e70205d91f.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {

                }
            },
            {
                "key": "AAD162834FFC93BFA23C",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-441.6875 -49.5",
                "parameters": {
                    "catFeaturesCol": [],
                    "featuresCol": [
                        "f1",
                        "f2",
                        "setosa",
                        "versicolor"
                    ],
                    "labelCol": [
                        "virginica"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "6352D047A4E7E36B4E60",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "BBEADFAF7BBE03C98A9F",
                "type": "DataSplit",
                "name": "\u6570\u636e\u62c6\u5206",
                "loc": "-316.6875 -35",
                "parameters": {
                    "random_state": "123456",
                    "test_size": "0.5"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "AAD162834FFC93BFA23C",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "2D6EF0854D2C1B44FEB4",
                "type": "BinaryCatBoostClassifier",
                "name": "\u4e8c\u5206\u7c7bCatBoost",
                "loc": "-112.6875 -137",
                "parameters": {
                    "loss_function": "Logloss",
                    "eval_metric": "Logloss",
                    "bootstrap_type": "Bayesian",
                    "leaf_estimation_method": "Gradient",
                    "iterations": 500,
                    "learning_rate": 0.03,
                    "depth": 6,
                    "min_data_in_leaf": 1,
                    "max_leaves": 31,
                    "l2_leaf_reg": 3,
                    "val": 1
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "BBEADFAF7BBE03C98A9F",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "B427C489AE5900E05AA9",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "13.3125 -21",
                "parameters": {
                    "keep_original_column": "1",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_02": {
                        "fromNodeId": "BBEADFAF7BBE03C98A9F",
                        "fromOutputId": "output_02"
                    },
                    "input_01": {
                        "fromNodeId": "2D6EF0854D2C1B44FEB4",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "E162BC8E1C960A9B74C5",
                "type": "BinaryClassifierEvaluation",
                "name": "\u4e8c\u5206\u7c7b\u8bc4\u4f30",
                "loc": "174.3125 -10.5",
                "parameters": {
                    "original_label_name": "virginica",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba",
                    "positive_label_value": "1"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "B427C489AE5900E05AA9",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "sleepTime": 2
    }
    run_pipeline(pipeline_json)


def binary_svm_evaluation_pipeline_test():
    pipeline_json = {
        "projectId": "test",
        "taskId": "test",
        "executionId": "test",
        "pipeItems": [
            {
                "key": "2D8FF3FE67AB84DAED06",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-574.1000061035156 75.81666040420532",
                "parameters": {
                    "filePath": "http://202.117.13.226:8082/BinaryClassificationOneHotData.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {
                }
            },
            {
                "key": "311B971B69C0AC3864FC",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-385.1000061035156 43.274993658065796",
                "parameters": {
                    "catFeaturesCol": [],
                    "featuresCol": [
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
                    "labelCol": [
                        "label"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "2D8FF3FE67AB84DAED06",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "2E5E72E480AA478A6929",
                "type": "DataSplit",
                "name": "\u6570\u636e\u62c6\u5206",
                "loc": "-168.10000610351562 9.941660642623901",
                "parameters": {
                    "random_state": "123456",
                    "test_size": 0.2
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "311B971B69C0AC3864FC",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "B2B41742A894E611C7C3",
                "type": "BinarySVMClassifier",
                "name": "\u4e8c\u5206\u7c7bSVM",
                "loc": "6.899993896484375 -36.64167284965515",
                "parameters": {
                    "kernel": "rbf",
                    "C": "1.0",
                    "tol": 0.001,
                    "gamma": "auto",
                    "max_iter": "10"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "2E5E72E480AA478A6929",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "CE383F76F6450CF7CEF0",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "184.89999389648438 48.399993896484375",
                "parameters": {
                    "keep_original_column": "1",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "B2B41742A894E611C7C3",
                        "fromOutputId": "output_01"
                    },
                    "input_02": {
                        "fromNodeId": "2E5E72E480AA478A6929",
                        "fromOutputId": "output_02"
                    }
                }
            },
            {
                "key": "5254B98131C5E0D7CDFF",
                "type": "BinaryClassifierEvaluation",
                "name": "\u4e8c\u5206\u7c7b\u8bc4\u4f30",
                "loc": "363.8999938964844 46.399993896484375",
                "parameters": {
                    "original_label_name": "label",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba",
                    "positive_label_value": "1"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "CE383F76F6450CF7CEF0",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "78B9BC7F2B64C02908D7",
                "type": "ModelSave",
                "name": "\u6a21\u578b\u4fdd\u5b58",
                "loc": "179.89999389648438 -77.51667165756226",
                "parameters": {
                    "save_path": "opt/model/save_model_example.pkl"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "B2B41742A894E611C7C3",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "sleepTime": 5
    }
    run_pipeline(pipeline_json)


def binary_gbdt_evaluation_pipeline_test_iris():
    pipeline_json = {
        "projectId": "gd_binary_more",
        "taskId": "gd_binary_more",
        "executionId": "test",
        "pipeItems": [
            {
                "key": "4F2568BEF45EC78AF06E",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-667.6875 -6",
                "parameters": {
                    "filePath": "http://202.117.13.226:8085/7d227e33-e873-4606-80bd-7820e52909fc.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {

                }
            },
            {
                "key": "A078DD49ECCBE06DABE3",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-519.6875 -6",
                "parameters": {
                    "catFeaturesCol": [],
                    "featuresCol": [
                        "f1",
                        "f2",
                        "setosa",
                        "versicolor"
                    ],
                    "labelCol": [
                        "virginica"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "4F2568BEF45EC78AF06E",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "374E94C7CA92F275C800",
                "type": "DataSplit",
                "name": "\u6570\u636e\u62c6\u5206",
                "loc": "-390.6875 -6",
                "parameters": {
                    "random_state": "123456",
                    "test_size": "0.3"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "A078DD49ECCBE06DABE3",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "72DD2FCA984F0E45DBDF",
                "type": "BinaryClassifierEvaluation",
                "name": "\u4e8c\u5206\u7c7b\u8bc4\u4f30",
                "loc": "88.3125 -6.9904052734375455",
                "parameters": {
                    "original_label_name": "virginica",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba",
                    "positive_label_value": "1"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "5E0BD5173BDBF1F9C607",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "5E0BD5173BDBF1F9C607",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "-55.6875 -6.995202636718744",
                "parameters": {
                    "keep_original_column": "1",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_02": {
                        "fromNodeId": "374E94C7CA92F275C800",
                        "fromOutputId": "output_02"
                    },
                    "input_01": {
                        "fromNodeId": "E5A75EDD00BD05350D04",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "E5A75EDD00BD05350D04",
                "type": "BinaryGradientBoostingClassifier",
                "name": "\u4e8c\u5206\u7c7bGBDT",
                "loc": "-214.375 155.24880065917972",
                "parameters": {
                    "loss": "deviance",
                    "learning_rate": 0.1,
                    "criterion": "friedman_mse",
                    "n_estimators": 100,
                    "n_iter_no_change": -1,
                    "validation_fraction": 0.1,
                    "val": 0,
                    "max_depth": 3,
                    "min_samples_split": 2,
                    "min_samples_leaf": 1,
                    "min_impurity_decrease": 0,
                    "min_impurity_split": 1e-07
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "374E94C7CA92F275C800",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "sleepTime": 2
    }
    run_pipeline(pipeline_json)


def multi_catboost_evaluation_pipeline_test():
    pipeline_json = {
        "projectId": "test",
        "taskId": "test",
        "executionId": "test",
        "pipeItems": [
            {
                "key": "46F6865E212A1AD8F2EE",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-919.3124999999995 -150.5",
                "parameters": {
                    "filePath": "http://202.117.13.226:8085/a866fa95-44ee-4243-afa3-7d5514534fdc.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {

                }
            },
            {
                "key": "1EA709B91359EA1ACA19",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-772.5000000000005 -149.25000000000003",
                "parameters": {
                    "catFeaturesCol": [],
                    "featuresCol": [
                        "f1",
                        "f2",
                        "setosa",
                        "versicolor"
                    ],
                    "labelCol": [
                        "virginica"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "46F6865E212A1AD8F2EE",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "1D90480E99E5E26BE034",
                "type": "MultiCatBoostClassifier",
                "name": "\u591a\u5206\u7c7bCatBoost",
                "loc": "-436.5 -227.25000000000006",
                "parameters": {
                    "loss_function": "MultiClass",
                    "eval_metric": "MultiClass",
                    "bootstrap_type": "Bayesian",
                    "leaf_estimation_method": "Gradient",
                    "iterations": "100",
                    "learning_rate": 0.03,
                    "val": 1,
                    "depth": 6,
                    "min_data_in_leaf": 1,
                    "max_leaves": 31,
                    "l2_leaf_reg": 3
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "F9E9D392AD750A3CDBEB",
                "type": "MultiClassifierEvaluation",
                "name": "\u591a\u5206\u7c7b\u8bc4\u4f30",
                "loc": "-161.6875 -150",
                "parameters": {
                    "original_label_name": "virginica",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "212892C7B9BE16164814",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "212892C7B9BE16164814",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "-298.5 -149.75",
                "parameters": {
                    "keep_original_column": "1",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "1D90480E99E5E26BE034",
                        "fromOutputId": "output_01"
                    },
                    "input_02": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_02"
                    }
                }
            },
            {
                "key": "5FD1BE3882C3A7D9919F",
                "type": "DataSplit",
                "name": "\u6570\u636e\u62c6\u5206",
                "loc": "-628.6875 -150",
                "parameters": {
                    "random_state": "123456",
                    "test_size": "0.8"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "1EA709B91359EA1ACA19",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "sleepTime": 2
    }
    run_pipeline(pipeline_json)


def multi_xgboost_evaluation_pipeline_test_6class():
    pipeline_json = {
        "projectId": "test",
        "taskId": "test",
        "executionId": "test",
        "pipeItems": [
            {
                "key": "46F6865E212A1AD8F2EE",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-919.3124999999995 -150.5",
                "parameters": {
                    "filePath": "http://202.117.13.226:8082/MultiClassificationData.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {

                }
            },
            {
                "key": "1EA709B91359EA1ACA19",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-772.5000000000005 -149.25000000000003",
                "parameters": {
                    "catFeaturesCol": [],
                    "featuresCol": [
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
                    "labelCol": [
                        "label"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "46F6865E212A1AD8F2EE",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "F9E9D392AD750A3CDBEB",
                "type": "MultiClassifierEvaluation",
                "name": "\u591a\u5206\u7c7b\u8bc4\u4f30",
                "loc": "-161.6875 -150",
                "parameters": {
                    "original_label_name": "label",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "212892C7B9BE16164814",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "212892C7B9BE16164814",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "-298.5 -149.75",
                "parameters": {
                    "keep_original_column": "0",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_02": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_02"
                    },
                    "input_01": {
                        "fromNodeId": "F26D3E64EB1BE1513539",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "5FD1BE3882C3A7D9919F",
                "type": "DataSplit",
                "name": "\u6570\u636e\u62c6\u5206",
                "loc": "-628.6875 -150",
                "parameters": {
                    "random_state": "123456",
                    "test_size": "0.3"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "1EA709B91359EA1ACA19",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "F26D3E64EB1BE1513539",
                "type": "MultiXGBoostClassifier",
                "name": "\u591a\u5206\u7c7bXGBoost",
                "loc": "-493.1874999999998 -186.24520263671883",
                "parameters": {
                    "objective": "multi:softmax",
                    "booster": "gbtree",
                    "eval_metric": "mlogloss",
                    "learning_rate": 0.1,
                    "n_estimators": 100,
                    "min_child_weight": 1,
                    "max_depth": 5,
                    "num_leaves": 31,
                    "reg_alpha": 0,
                    "reg_lambda": 0,
                    "val": 1
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "sleepTime": 2
    }
    run_pipeline(pipeline_json)


def regression_catboost_evaluation_pipeline_test():
    pipeline_json = {
        "projectId": "test",
        "taskId": "test",
        "executionId": "test",
        "pipeItems": [
            {
                "key": "0CAC2F7C9FBA3BD78251",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-834.8124999999998 -197",
                "parameters": {
                    "filePath": "http://202.117.13.226:8082/RegressionData.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {

                }
            },
            {
                "key": "B75DAC90740AB3DA7505",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-589.6249999999998 -197.5",
                "parameters": {
                    "catFeaturesCol": [],
                    "featuresCol": [
                        "1stFlrSF",
                        "2ndFlrSF",
                        "SaleType_WD",
                        "SaleType_Oth",
                        "BedroomAbvGr",
                        "Alley",
                        "3SsnPorch"
                    ],
                    "labelCol": [
                        "label"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "4CF7A9B8F80A5D2F1765",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "4CF7A9B8F80A5D2F1765",
                "type": "AttributeSelect",
                "name": "\u5c5e\u6027\u9009\u62e9",
                "loc": "-705.9999999999998 -197",
                "parameters": [
                    {
                        "name": "1stFlrSF",
                        "type": "FLOAT",
                        "attribute": 0
                    },
                    {
                        "name": "2ndFlrSF",
                        "type": "FLOAT",
                        "attribute": 0
                    },
                    {
                        "name": "label",
                        "type": "FLOAT",
                        "attribute": 0
                    },
                    {
                        "name": "SaleType_WD",
                        "type": "INT",
                        "attribute": 0
                    },
                    {
                        "name": "SaleType_Oth",
                        "type": "INT",
                        "attribute": 0
                    },
                    {
                        "name": "BedroomAbvGr",
                        "type": "FLOAT",
                        "attribute": 0
                    },
                    {
                        "name": "Alley",
                        "type": "FLOAT",
                        "attribute": 0
                    },
                    {
                        "name": "3SsnPorch",
                        "type": "FLOAT",
                        "attribute": 0
                    }
                ],
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "0CAC2F7C9FBA3BD78251",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "6B8AE7D77FEA4E465A3C",
                "type": "CatBoostRegression",
                "name": "CatBoost\u56de\u5f52",
                "loc": "-181.43749999999994 -261.99999999999994",
                "parameters": {
                    "loss_function": "RMSE",
                    "eval_metric": "RMSE",
                    "bootstrap_type": "Bayesian",
                    "leaf_estimation_method": "Gradient",
                    "iterations": 300,
                    "learning_rate": 0.03,
                    "depth": 6,
                    "min_data_in_leaf": 1,
                    "max_leaves": 31,
                    "l2_leaf_reg": 3,
                    "val": 0
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "AA1A81FDE26BC6E439C2",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "743D723D690E96805459",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "-57.8125 -194.99999999999997",
                "parameters": {
                    "keep_original_column": "1",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "6B8AE7D77FEA4E465A3C",
                        "fromOutputId": "output_01"
                    },
                    "input_02": {
                        "fromNodeId": "AA1A81FDE26BC6E439C2",
                        "fromOutputId": "output_02"
                    }
                }
            },
            {
                "key": "9D74F3EC568FD44F43AF",
                "type": "RegressionEvaluation",
                "name": "\u56de\u5f52\u8bc4\u4f30",
                "loc": "74.81249999999991 -195",
                "parameters": {
                    "original_score_name": "label",
                    "predict_score_name": "predict_label"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "743D723D690E96805459",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "AA1A81FDE26BC6E439C2",
                "type": "DataSplit",
                "name": "\u6570\u636e\u62c6\u5206",
                "loc": "-450.6875 -195",
                "parameters": {
                    "random_state": "123456",
                    "test_size": "0.5"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "B75DAC90740AB3DA7505",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "sleepTime": 2
    }
    run_pipeline(pipeline_json)


def binary_xgboost_evaluation_pipeline_test():
    pipeline_json = {}
    run_pipeline(pipeline_json)


def test():
    pipeline_json = {
        "projectId": "test",
        "taskId": "test",
        "pipeItems": [
            {
                "key": "46F6865E212A1AD8F2EE",
                "type": "ReadCSV",
                "name": "\u8bfb\u53d6CSV",
                "loc": "-919.3124999999995 -150.5",
                "parameters": {
                    "filePath": "http://202.117.13.226:8082/MultiClassificationData.csv",
                    "segment": ",",
                    "firstRowNames": "1"
                },
                "processed": 0,
                "inputs": {

                }
            },
            {
                "key": "1EA709B91359EA1ACA19",
                "type": "PropertyRoleSetting",
                "name": "\u5c5e\u6027\u8bbe\u7f6e",
                "loc": "-772.5000000000005 -149.25000000000003",
                "parameters": {
                    "catFeaturesCol": [],
                    "featuresCol": [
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
                    "labelCol": [
                        "label"
                    ]
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "46F6865E212A1AD8F2EE",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "212892C7B9BE16164814",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "-298.5 -149.75",
                "parameters": {
                    "keep_original_column": "0",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba"
                },
                "processed": 0,
                "inputs": {
                    "input_02": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_02"
                    },
                    "input_01": {
                        "fromNodeId": "F26D3E64EB1BE1513539",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "5FD1BE3882C3A7D9919F",
                "type": "DataSplit",
                "name": "\u6570\u636e\u62c6\u5206",
                "loc": "-628.6875 -150",
                "parameters": {
                    "random_state": "123456",
                    "test_size": "0.3"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "1EA709B91359EA1ACA19",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "F26D3E64EB1BE1513539",
                "type": "MultiXGBoostClassifier",
                "name": "\u591a\u5206\u7c7bXGBoost",
                "loc": "-493.1874999999998 -186.24520263671883",
                "parameters": {
                    "objective": "multi:softmax",
                    "booster": "gbtree",
                    "eval_metric": "mlogloss",
                    "learning_rate": 0.1,
                    "n_estimators": 100,
                    "min_child_weight": 1,
                    "max_depth": 5,
                    "num_leaves": 31,
                    "reg_alpha": 0,
                    "reg_lambda": 0,
                    "val": 1
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "212892C7B9BE161648142",
                "type": "Prediction",
                "name": "\u6570\u636e\u9884\u6d4b",
                "loc": "-281.125 18.4669555664143",
                "parameters": {
                    "keep_original_column": "1",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba",
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "DBD6656BFDCCE15EB6C7",
                        "fromOutputId": "output_01"
                    },
                    "input_02": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_02"
                    }
                }
            },
            {
                "key": "DBD6656BFDCCE15EB6C7",
                "type": "MultiLogisticRegressionClassifier",
                "name": "\u591a\u5206\u7c7b\u903b\u8f91\u56de\u5f52",
                "loc": "-470.328125 78.39152221679285",
                "parameters": {
                    "fit_intercept": "1",
                    "max_iter": 100,
                    "penalty_type": "l2",
                    "l2_reg": 1,
                    "solver": "lbfgs"
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "5FD1BE3882C3A7D9919F",
                        "fromOutputId": "output_01"
                    }
                }
            },
            {
                "key": "F9E9D392AD750A3CDBEB2",
                "type": "MultiClassifierEvaluation",
                "name": "\u591a\u5206\u7c7b\u8bc4\u4f30",
                "loc": "-161.5 28.60847778320715",
                "parameters": {
                    "original_label_name": "label",
                    "predict_label_name": "predict_label",
                    "predict_proba_name": "predict_proba",
                },
                "processed": 0,
                "inputs": {
                    "input_01": {
                        "fromNodeId": "212892C7B9BE161648142",
                        "fromOutputId": "output_01"
                    }
                }
            }
        ],
        "executionId": "06CBD1C824381671D1B8BEE94A7B0282CBC8429D589E32DAA0466851DF315602",
        "sleepTime": 1
    }
    run_pipeline(pipeline_json)


# 执行程序
if __name__ == '__main__':
    RedisInstance("202.117.13.226", 6379)

    # binary_catboost_evaluation_pipeline_test()
    binary_catboost_evaluation_pipeline_test_iris()
    # binary_svm_evaluation_pipeline_test()
    # binary_gbdt_evaluation_pipeline_test_iris()
    # multi_catboost_evaluation_pipeline_test()
    # multi_xgboost_evaluation_pipeline_test_6class()
    # regression_catboost_evaluation_pipeline_test()

    # binary_xgboost_evaluation_pipeline_test()
    test()
