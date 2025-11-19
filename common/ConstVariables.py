#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ConstVariables.py
# @Author: xin_xu
# @Date  : 2019/6/29
# @Desc  : 系统常量的定义

# redis中key的分隔符
REDIS_KEY_SPLITER = "_"

# Redis中的dbindex保存的数据
REDIS_DB_INDEX_FOR_PIPELINE_EXECUTION_RESULT = 0;
REDIS_DB_INDEX_FOR_PIPELINE_DATASOURCE_CACHE = 1;
REDIS_DB_INDEX_FOR_PLATFORM_LOGIN_TOKEN = 2;

# 当前任务的执行状态
TASK_IS_RUNNING = -2
TASK_IS_FAILED = -1
TASK_IS_SUCCESS = 1
TASK_IS_STOPPED = 2

# 任务强制结束的标志
TASK_FORCE_STOP_TRUE = 1
TASK_FORCE_STOP_FALSE = 0

# file名字的分隔符
FILE_NAME_SPLITER = "_"
FILE_DIR_SPLITER = "/"

# 数字型比较
DIGITAL_EQUAL = "="
DIGITAL_NOT_EQUAL = "!="
DIGITAL_GREATER_THAN = ">"
DIGITAL_GREATER_EQUAL_THAN = ">="
DIGITAL_LESS_THAN = "<"
DIGITAL_LESS_EQUAL_THAN = "<="

# 字符型比较
CHAR_EQUAL = "=="
CHAR_CONTAINS = "contains"
CHAR_NOT_CONTAINS = "not contains"
CHAR_START_WITH = "start with"
CHAR_END_WITH = "end with"

#拼接方式
DATA_MERGE_AXIS = {"row": 0, "column": 1}

# 算子执行成功失败及input和output端口ID定义的前缀
ALGORITHM_EXECUTE_RESULT = "result"
ALGORITHM_EXECUTE_ERROR_CODE = "errorCode"
ALGORITHM_EXECUTE_ERROR_DETAIL = "errorDetail"
INPUT_PORT_PREFIX = "input_"
OUTPUT_PORT_PREFIX = "output_"

# 数据源的访问类型
DATA_SOURCE_VISIT_TYPE_HTTP = "HTTP"
DATA_SOURCE_VISIT_TYPE_HDFS = "HDFS"

'''
#ModelEntity参数
'''
# 预测方法
PREDICT = "predict"
PREDICT_PROBA = "predict_proba"
PREDICT_NULL = None
PREDICT_PROBA_NUll = None

# 模型参数为None
NONE = None

# 解决前端不能传True和False

TRUE_STR = "1"
TRUE_INT = 1
FALSE_STR = "0"
FALSE_INT = 0

# 0值
ZERO = 0

# 模型类型
BINARY_CLASSIFIER = "BinaryClassifier"  # 二分类
MUTI_CLASSIFIER = "MutiClassifier"  # 多分类
REGRESSION = "Regression"  # 回归
CLUSTER = "Cluster"  # 聚类
LSTM = "LSTM" #LSTM模型
AUTOREGRESSION = "AutoRegression" #自回归

# 补全方法
CONSTANT_VALUE_IMPUTER = "SpecificImputer"
STATISTIC_VALUE_IMPUTER = "StaticImputer"
STATISTIC_VALUE_IMPUTER_MEAN = "mean"
STATISTIC_VALUE_IMPUTER_MEDIAN = "median"
STATISTIC_VALUE_IMPUTER_MEDIAN_MOST_FREQUENT = "most_frequent"
INTERPOLATION_IMPUTER = "LinearImputer"

# 排序方法对应关系
DATA_FRAME_SORTING_TYPE = {"TRUE": True, "FALSE": False}

# 离散方法
DISCRETE_METHOD_BY_EQUAL_WIDTH = "aequilate"
DISCRETE_METHOD_BY_SELF_DEFINE_INTERVAL = "selfdefine"
DISCRETE_METHOD_BY_EQUAL_FREQUENCY = "isofrequency"

# 标准化方法
STANDANDIZATION_METHOD_BY_Z_SCORE = "z_score"
STANDANDIZATION_METHOD_BY_MIN_MAX = "min_max"
STANDANDIZATION_METHOD_BY_DECIMAL = "decimal"

# 正态检验方法
NORMAL_DISTRIBUTION_TEST_KS_TEST = "KS_TEST"
NORMAL_DISTRIBUTION_TEST_SKEW_TEST = "SKEW_TEST"
NORMAL_DISTRIBUTION_TEST_KURT_TEST = "KURT_TEST"

# 抽样是否有放回对应关系
DATA_FRAME_SAMPLE_REPLACE = {"True": True, "False": False}

# DataFrame的数据类型对应关系
DATA_FRAME_COLUMN_TYPE_DEFAULT = "STRING"
DATA_FRAME_COLUMN_TYPE_CONVERTER_TO_STRING_TYPE = {"object": "STRING", "bool": "BOOLEAN", "uint8": "INT", "uint16": "INT", "uint32": "INT", "uint64": "INT", "int16": "INT", "int32": "INT", "int64": "INT", "float16": "FLOAT", "float32": "FLOAT", "float64": "FLOAT", "datetime64[ns]": "DATE"}
DATA_FRAME_COLUMN_TYPE_CONVERTER_TO_DATA_TYPE = {"STRING": "object", "BOOLEAN": "bool", "INT": "int", "FLOAT": "float", "DATE":"datetime"}

# 可以处理类别型参数的mode_name
MODEL_WITH_CATEGORY = {"BinaryCatBoostClassifier": "cat_features",
                       "BinaryLightGBMClassifier": "categorical_feature",
                       "MultiCatBoostClassifier": "cat_features",
                       "MultiLightGBMClassifier":"categorical_feature",
                       "CatBoostRegression": "cat_features",
                       "LightGBMRegression": "categorical_feature",
                       "KPrototypes": "categorical"}

# 模型的临时保存路径
TEMP_MODEL_SAVE_PATH = "./"


# 定义一些取值范围时的数
MAX_INT = 999999
MAX_FLOAT = 999999.0
MIN_INT = -999999
MIN_FLOAT = -999999.0