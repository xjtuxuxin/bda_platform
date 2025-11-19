#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : PreprocessTestCase.py
# @Author: xin_xu
# @Date  : 2019/7/3
# @Desc  : 数据预处理测试用例
from algorithmproc.datasource.FileReadCSV import *
from algorithmproc.datasource.FileReadTXT import *
from algorithmproc.preprocess.DataConvertDataFilter import *
from algorithmproc.preprocess.DataCleanerDataImputer import *
from algorithmproc.preprocess.DataPredictiveImputer import *
from algorithmproc.preprocess.DataCleannerLocalOutlierFactor import *
from algorithmproc.preprocess.DataCleannerIForest import *
from algorithmproc.preprocess.DataCleannerSiGuass import *
from algorithmproc.preprocess.DataCleannerInterQuartileRange import *
from algorithmproc.preprocess.DataCleannerDropDuplicate import *
from algorithmproc.preprocess.DataConvertTypeConvert import *
from algorithmproc.preprocess.DataConvertAttributeRename import *
from algorithmproc.preprocess.DataConvertDataSort import *
from algorithmproc.preprocess.DataConvertDataConnect import *
from algorithmproc.preprocess.DataConvertDataMerge import *
from algorithmproc.preprocess.DataConvertReplaceValue import *
from algorithmproc.preprocess.DataConvertAttibuteSelect import *
from algorithmproc.discovery.DataDiscoveryDataDistribution import *
from algorithmproc.discovery.DataDiscoveryDataCorrelation import *
from algorithmproc.discovery.DataDiscoveryNormalDistributionTest import *
from algorithmproc.discovery.DataDiscoveryTTest import *
from algorithmproc.discovery.DataDiscoveryFTest import *
from algorithmproc.discovery.DataDiscoveryDataStatistics import *
from algorithmproc.discovery.DataDiscoveryDistanceMultivariance import *
from algorithmproc.discovery.DataDiscoveryMissingValueDetection import *
from algorithmproc.preprocess.DataConvertTimeSliding import *
from algorithmproc.feature_engineer.AttributeGenerated import *
import pandas as pd
pd.set_option('display.max_columns', 1000)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 1000)

# 测试数据过滤
def data_convert_data_filter_test():
    csv_req = FileReadTXTRequest(
        #{"filePath": "http://202.117.13.226:8082/train.csv", "segment": ",", "firstRowNames": True})
        {"filePath": "C:/Users/lixing/Desktop/datatraining.txt", "segment": ",", "firstRowNames": True})
    resp1 = csv_req.algorithm_process()
    csv_req1 = FileReadTXTRequest(
        # {"filePath": "http://202.117.13.226:8082/train.csv", "segment": ",", "firstRowNames": True})
        {"filePath": "C:/Users/lixing/Desktop/datatest.txt", "segment": ",", "firstRowNames": True})
    resp3 = csv_req1.algorithm_process()
    # data_distribute = DataDiscoveryNormalDistributionTest(
    #     [
    #         {"name": "PassengerId", "alpha": 0.05, "method":"KS_TEST"},
    #         {"name": "Pclass", "alpha": 0.06, "method":"SKEW_TEST"},
    #         {"name": "Survived", "alpha": 0.06, "method": "KURT_TEST"}
    #     ],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # rep2 = data_distribute.algorithm_process()
    # 过滤测试
    # data_filter = DataConvertDataFilterRequest(
    #                                             #  [{"name": "Pclass", "condition": ">", "value": "1"},
    #                                             #  {"name": "PassengerId", "condition": ">", "value": "10"},
    #                                             # {"name": "Sex", "condition": "==", "value": "'male'"},
    #                                             # {"name": "Name", "condition": "contains", "value": "B"},
    #                                               # {"name": "Name", "condition": "start with", "value": "S"},
    #                                               # {"name": "Name", "condition": "end with", "value": "n"}
    #     [{"name": "PassengerId", "condition": ">", "value": "100"},
    #      {"name": "PassengerId", "condition": "<", "value": "800"},
    #      {"name": "Pclass", "condition": "==", "value": "1"}
    #                                              ],
    #                                            resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # resp2 = data_filter.algorithm_process()
    #缺失值补全
    # data_filter = DataCleanerDataImputerRequest([{"name": "Pclass", "value": "50","method":"指定值补全","imputermethod":"NONE"},
    #                                            {"name": "Survived", "value": "NONE","method":"统计值补全","imputermethod":"均值"},
    #                                               {"name": "Pclass", "value": "NONE", "method": "统计值补全","imputermethod": "中值"},
    #                                                {"name": "Age", "value": "NONE", "method": "统计值补全","imputermethod": "众数"}],
    #                                                                                      resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # resp2 = data_filter.algorithm_process()
    # 预测值补全
    # data_filter = DataPredictiveImputerRequest(
    #     [{"name": "Survived", "method": "KNN"},
    #      {"name": "Age", "method": "KNN"},
    #      {"name": "Fare", "method": "KNN"}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # resp2 = data_filter.algorithm_process()
    # LOF离群点检测
    # data_filter = DataCleanerLocalOutlierFactorRequest(
    #         {"n_neighbors": "10", "algorithm": "auto", "threshold": "2","contamination":0.1},
    #        resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # resp2 = data_filter.algorithm_process()
    # IForest离群点检测
    # data_filter = DataCleanerIForestRequest(
    #             {"max_samples": "auto", "max_features": "1", "bootstrap": "false", "contamination": "0.1"},
    #            resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)

    # print(resp2[OUTPUT_PORT_PREFIX + "02"].data_frame)
    # print(resp2[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # print(resp2[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # print(resp2[OUTPUT_PORT_PREFIX + "02"].data_frame)
    # print(resp2[OUTPUT_PORT_PREFIX + "03"].data_frame)
    # print(resp2[OUTPUT_PORT_PREFIX + "04"].data_frame)
    # SiGauss离群点检测
    # data_filter = DataCleanerSiGaussRequest(
    #             [{"name": "Fare", "threshold": "0.997"},
    #              {"name": "Age", "threshold": "0.992"}],
    #             resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # resp2 = data_filter.algorithm_process()
    # IQR离群点检测
    # data_filter = DataCleanerInterQuartileRangeRequest(
    #     [{"name": "Fare"},
    #      {"name": "Age"}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    #去重
    # data_filter = DataCleanerDropDuplicatesRequest(
    #         [{"name": "Sex", "method": "first"},
    #          {"name": "Pclass", "method": "first"}],
    #        resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    #数据类型转换
    # data_filter = DataConvertTypeConvertRequest(
    #                  [{"name": "PassengerId", "type": "FLOAT"},
    #                   {"name": "Survived", "type": "FLOAT"}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame_entity)
    # resp2 = data_filter.algorithm_process()
    #属性重命名
    # data_filter = DataConvertAttributeRenameRequest(
    #                      [{"name": "Fare", "newname": "Fare1"},
    #                       {"name": "Sex", "newname": "Sex1"}],
    #                     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # data_filter = DataConvertDataSortRequest(
    #     [{"name": "Fare", "method": "升序"},
    #      {"name": "Age", "method": "降序"}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    #数据连接
    # data_filter = DataConvertDataConnectRequest(
    #     [{"how": "inner", "left_on": "PassengerId", "right_on": "Pclass"},
    #      {"how": "inner", "left_on": "Survived", "right_on": "SibSp"}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame, resp3[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # resp2 = data_filter.algorithm_process()
    # 数据合并
    data_filter = DataConvertDataMergeRequest(
        {"join": "outer","concat":"row"},
        resp1[OUTPUT_PORT_PREFIX + "01"].data_frame, resp3[OUTPUT_PORT_PREFIX + "01"].data_frame)
    resp2 = data_filter.algorithm_process()
    #数值替换
    # data_filter = DataConvertReplaceValueRequest(
    #         [{"name": "Sex", "original_value": "male","replace_value":"A","regex":"否"},
    #          {"name": "Sex", "original_value": "female", "replace_value": "B","regex":"否"},
    #          {"name": "Parch", "original_value": "0", "replace_value": "2", "regex": "否"},
    #          {"name": "Parch", "original_value": "1", "replace_value": "3", "regex": "否"},
    #          {"name": "Survived", "original_value": "1", "replace_value": "5", "regex": "否"},
    #          {"name": "PassengerId", "original_value": "1", "replace_value": "10", "regex": "否"}
    #          ],
    #         resp1[OUTPUT_PORT_PREFIX + "01"])
    # resp2 = data_filter.algorithm_process()
    # data_distribute = DataDiscoveryDataCorrelation(
    #     [{"name": "PassengerId"},
    #      {"name": "Pclass"}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # rep2 = data_distribute.algorithm_process()
    # data_filter = DataConvertAttributeSelectRequest(
    #     [{"name": "Sex","type":Object,"attribute":0},
    #      {"name": "Name","type":Object,"attribute":0}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # data_distribute = DataDiscoveryTTest(
    #         # {"name": "PassengerId", "alpha": 0.05, "kind": "1","side":1,"mean":0},
    #     {"name": ["PassengerId","Pclass"], "alpha": 0.05, "kind": "2", "side": 2, "mean": 0},
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # rep2 = data_distribute.algorithm_process()
    # data_distribute = DataDiscoveryFTest(
    #     # {"name": "PassengerId", "alpha": 0.05, "kind": "1","side":1,"mean":0},
    #     {"name": ["PassengerId", "Pclass"], "alpha": 0.05, "side": 2},
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # rep2 = data_distribute.algorithm_process()
    # data_distribute = DataDiscoveryDataStatistics(
    #     [{"name": "PassengerId"},
    #      {"name": "Pclass"}],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # rep2 = data_distribute.algorithm_process()
    # data_distribute = DataDiscoveryDistanceMultivariance(
    #     {"independent_variable":["PassengerId","Pclass","Survived"],
    #      "dependent_variable":"Survived",
    #      "method":"independence",
    #      "variable_method":"pairwise",
    #      "alpha": 0.05
    #      },
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # rep2 = data_distribute.algorithm_process()
    # data_missing = DataDiscoveryMissingValueDetection(
    #     #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    #     # rep2 = data_missing.algorithm_process()
    # data_sliding = DataConvertTimeSlidingRequest(
    #     #     {
    #     #           "look_back":4,
    #     #            "look_forward":3,
    #     #            },
    #     #           resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # attribute_generated = AttributeGeneratedRequest(
    #     [
    #         {"name": "PassengerId1","expression":"passengerId1 = PassengerId+Fare-Age+sqrt(PassengerId)-log(PassengerId)+exp(PassengerId)"},
    #         {"name": "PassengerId2",
    #          "expression": "passengerId2 = PassengerId+Fare-Age+sqrt(PassengerId)-log(PassengerId)+exp(PassengerId)"}
    #     ],
    #     resp1[OUTPUT_PORT_PREFIX + "01"].data_frame)
    # rep2 = attribute_generated.algorithm_process()

# 测试主程序
def __main__():
    data_convert_data_filter_test()


# 执行程序
__main__()