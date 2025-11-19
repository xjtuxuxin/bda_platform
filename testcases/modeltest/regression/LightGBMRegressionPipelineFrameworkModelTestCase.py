#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : LightGBMRegressionPipelineFrameworkModelTestCase.py
# @Author: huan_liu
# @Date  : 2019/7/10
# @Desc  : 测试从数据中读取后训练模型的pipline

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
                            "filePath": "http://202.117.13.226:8082/RegressionData.csv",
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
                            "featuresCol": ["1stFlrSF", "2ndFlrSF", "3SsnPorch", "Alley", "BedroomAbvGr", "BsmtCond",
                                            "BsmtExposure", "BsmtFinSF1", "BsmtFinSF2", "BsmtFinType1", "BsmtFinType2",
                                            "BsmtFullBath", "BsmtHalfBath", "BsmtQual", "BsmtUnfSF", "CentralAir",
                                            "EnclosedPorch", "ExterCond", "ExterQual", "Fence", "FireplaceQu",
                                            "Fireplaces", "FullBath", "Functional", "GarageArea", "GarageCars",
                                            "GarageCond", "GarageFinish", "GarageQual", "GarageYrBlt", "GrLivArea",
                                            "HalfBath", "HeatingQC", "KitchenAbvGr", "KitchenQual", "LandSlope",
                                            "LotArea", "LotFrontage", "LotShape", "LowQualFinSF", "MSSubClass",
                                            "MasVnrArea", "MiscVal", "MoSold", "OpenPorchSF", "OverallCond",
                                            "OverallQual", "PavedDrive", "PoolArea", "PoolQC", "ScreenPorch", "Street",
                                            "TotRmsAbvGrd", "TotalBsmtSF", "WoodDeckSF", "YearBuilt", "YearRemodAdd",
                                            "YrSold", "TotalSF", "BldgType_1Fam", "BldgType_2fmCon", "BldgType_Duplex",
                                            "BldgType_Twnhs", "BldgType_TwnhsE", "Condition1_Artery",
                                            "Condition1_Feedr", "Condition1_Norm", "Condition1_PosA", "Condition1_PosN",
                                            "Condition1_RRAe", "Condition1_RRAn", "Condition1_RRNe", "Condition1_RRNn",
                                            "Condition2_Artery", "Condition2_Feedr", "Condition2_Norm",
                                            "Condition2_PosA", "Condition2_PosN", "Condition2_RRAe", "Condition2_RRAn",
                                            "Condition2_RRNn", "Electrical_FuseA", "Electrical_FuseF",
                                            "Electrical_FuseP", "Electrical_Mix", "Electrical_SBrkr",
                                            "Exterior1st_AsbShng", "Exterior1st_AsphShn", "Exterior1st_BrkComm",
                                            "Exterior1st_BrkFace", "Exterior1st_CBlock", "Exterior1st_CemntBd",
                                            "Exterior1st_HdBoard", "Exterior1st_ImStucc", "Exterior1st_MetalSd",
                                            "Exterior1st_Plywood", "Exterior1st_Stone", "Exterior1st_Stucco",
                                            "Exterior1st_VinylSd", "Exterior1st_Wd Sdng", "Exterior1st_WdShing",
                                            "Exterior2nd_AsbShng", "Exterior2nd_AsphShn", "Exterior2nd_Brk Cmn",
                                            "Exterior2nd_BrkFace", "Exterior2nd_CBlock", "Exterior2nd_CmentBd",
                                            "Exterior2nd_HdBoard", "Exterior2nd_ImStucc", "Exterior2nd_MetalSd",
                                            "Exterior2nd_Other", "Exterior2nd_Plywood", "Exterior2nd_Stone",
                                            "Exterior2nd_Stucco", "Exterior2nd_VinylSd", "Exterior2nd_Wd Sdng",
                                            "Exterior2nd_Wd Shng", "Foundation_BrkTil", "Foundation_CBlock",
                                            "Foundation_PConc", "Foundation_Slab", "Foundation_Stone",
                                            "Foundation_Wood", "GarageType_2Types", "GarageType_Attchd",
                                            "GarageType_Basment", "GarageType_BuiltIn", "GarageType_CarPort",
                                            "GarageType_Detchd", "GarageType_None", "Heating_Floor", "Heating_GasA",
                                            "Heating_GasW", "Heating_Grav", "Heating_OthW", "Heating_Wall",
                                            "HouseStyle_1.5Fin", "HouseStyle_1.5Unf", "HouseStyle_1Story",
                                            "HouseStyle_2.5Fin", "HouseStyle_2.5Unf", "HouseStyle_2Story",
                                            "HouseStyle_SFoyer", "HouseStyle_SLvl", "LandContour_Bnk",
                                            "LandContour_HLS", "LandContour_Low", "LandContour_Lvl", "LotConfig_Corner",
                                            "LotConfig_CulDSac", "LotConfig_FR2", "LotConfig_FR3", "LotConfig_Inside",
                                            "MSZoning_C (all)", "MSZoning_FV", "MSZoning_RH", "MSZoning_RL",
                                            "MSZoning_RM", "MasVnrType_BrkCmn", "MasVnrType_BrkFace", "MasVnrType_None",
                                            "MasVnrType_Stone", "MiscFeature_Gar2", "MiscFeature_None",
                                            "MiscFeature_Othr", "MiscFeature_Shed", "MiscFeature_TenC",
                                            "Neighborhood_Blmngtn", "Neighborhood_Blueste", "Neighborhood_BrDale",
                                            "Neighborhood_BrkSide", "Neighborhood_ClearCr", "Neighborhood_CollgCr",
                                            "Neighborhood_Crawfor", "Neighborhood_Edwards", "Neighborhood_Gilbert",
                                            "Neighborhood_IDOTRR", "Neighborhood_MeadowV", "Neighborhood_Mitchel",
                                            "Neighborhood_NAmes", "Neighborhood_NPkVill", "Neighborhood_NWAmes",
                                            "Neighborhood_NoRidge", "Neighborhood_NridgHt", "Neighborhood_OldTown",
                                            "Neighborhood_SWISU", "Neighborhood_Sawyer", "Neighborhood_SawyerW",
                                            "Neighborhood_Somerst", "Neighborhood_StoneBr", "Neighborhood_Timber",
                                            "Neighborhood_Veenker", "RoofMatl_CompShg", "RoofMatl_Membran",
                                            "RoofMatl_Metal", "RoofMatl_Roll", "RoofMatl_Tar&Grv", "RoofMatl_WdShake",
                                            "RoofMatl_WdShngl", "RoofStyle_Flat", "RoofStyle_Gable",
                                            "RoofStyle_Gambrel", "RoofStyle_Hip", "RoofStyle_Mansard", "RoofStyle_Shed",
                                            "SaleCondition_Abnorml", "SaleCondition_AdjLand", "SaleCondition_Alloca",
                                            "SaleCondition_Family", "SaleCondition_Normal", "SaleCondition_Partial",
                                            "SaleType_COD", "SaleType_CWD", "SaleType_Con", "SaleType_ConLD",
                                            "SaleType_ConLI", "SaleType_ConLw", "SaleType_New", "SaleType_Oth",
                                            "SaleType_WD"],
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
                    "type": "LightGBMRegression",
                    "name": "LightGBM回归",
                    "processed": 0,
                    "parameters":
                        {
                            "objective": "regression",
                            "boosting_type": "gbdt",
                            "eval_metric": "RMSE",
                            "learning_rate": 0.1,
                            "n_estimators": 10,
                            "min_split_gain": 0,
                            "max_depth": 5,
                            "min_child_samples": 8,
                            "num_leaves": 31,
                            "reg_alpha": 0.0,
                            "reg_lambda": 0.0,
                            "val": 1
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
