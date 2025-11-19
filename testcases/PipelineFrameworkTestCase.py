#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : PipelineFrameworkTestCase.py
# @Author: xin_xu
# @Date  : 2019/7/3
# @Desc  : 整个pipeline流程的测试用例
from frameworks.PipleineFramework import *

pd.set_option('display.max_columns', 1000)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 1000)


# 测试整个pipeline框架
def pipeline_framework_test():
    pipeline_json = {"projectId":"1f3e071a-ed44-4e36-ad1f-34d460c582b5","taskId":"AADD2AF21AE5B1313F6B5B71146F340A","platform":1,"pipeItems":[{"key":"E495BE67BDF2C5889298187D79F847DD","type":"ReadCSV","name":"ceshi","loc":"-490.0749969482422 -20.099998474121094","parameters":{"visitType":"HTTP","filePath":"http://202.117.13.231:8087/datasources/27ff5f1d-7826-4a13-b3c8-e84caf22ba55.csv","tabSegment":0,"spaceSegment":0,"segment":",","firstRowNames":"1"},"needProcess":1,"processed":0,"inputs":{}},{"key":"27ED591A38FC0B2E2C53FE7BC16C9CB0","type":"AttributeSelect","name":"\xe5\xb1\x9e\xe6\x80\xa7\xe9\x80\x89\xe6\x8b\xa9","loc":"-237.0749969482422 -41.099998474121094","parameters":[{"name":"PassengerId","type":"INT","attribute":0},{"name":"Survived","type":"INT","attribute":0},{"name":"Pclass","type":"INT","attribute":0},{"name":"Name","type":"STRING","attribute":0},{"name":"Sex","type":"STRING","attribute":0},{"name":"Age","type":"FLOAT","attribute":0},{"name":"SibSp","type":"INT","attribute":0},{"name":"Parch","type":"INT","attribute":0},{"name":"Ticket","type":"STRING","attribute":0},{"name":"Fare","type":"FLOAT","attribute":0},{"name":"Cabin","type":"STRING","attribute":0}],"needProcess":1,"processed":0,"inputs":{"input_01":[{"fromNodeId":"E495BE67BDF2C5889298187D79F847DD","fromOutputId":"output_01"}]}}],"executionId":"9850AEA3DA19E873F777DB9571CC539FA9CCEEEAA88C5579D5AE81A436B44042","sleepTime":1}
    run_pipeline(pipeline_json)


# 测试主程序
def __main__():
    RedisInstance("202.117.13.231", 6379, "123456")
    pipeline_framework_test()


# 执行程序
__main__()
