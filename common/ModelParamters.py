#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ModelParamters.py
# @Author: liu_huan
# @Date  : 2019/6/29
# @Desc  : 模型参数的定义

from common.ConstVariables import *

# model_parameters = {
#             "iterations": {
#                 "now_value": self.__iterations,
#                 "type": "Int",
#                 "range": [1, MAX_INT],
#                 "auto_state": "T"
#             },
#             "eval_metric": {
#                 "now_value": self.__eval_metric,
#                 "type": "String",
#                 "range": ['Logloss', 'CrossEntropy', 'Precision', 'Recall', 'F1', 'BalancedAccuracy',
#                           'BalancedErrorRate', 'MCC',
#                           'Accuracy', 'CtrFactor', 'AUC', 'BrierScore', 'HingeLoss', 'ZeroOneLoss', 'Kappa',
#                           'WKappa',
#                           'LogLikelihoodOfPrediction'],
#                 "auto_state": "F"
#             },
#             "bootstrap_type": {
#                 "now_value": self.__bootstrap_type,
#                 "type": "String",
#                 "range": ['Bayesian', 'Bernoulli', 'MVS', 'No'],
#                 "auto_state": "T"
#             },
#             "leaf_estimation_method": {
#                 "now_value": self.__leaf_estimation_method,
#                 "type": "String",
#                 "range": ['Newton', 'Gradient'],
#                 "auto_state": "T"
#             },
#             "learning_rate": {
#                 "now_value": self.__learning_rate,
#                 "type": "Float",
#                 "range": [0.0, MAX_FLOAT],
#                 "auto_state": "T"
#             },
#             "depth": {
#                 "now_value": self.__depth,
#                 "type": "Int",
#                 "range": [1, MAX_INT],
#                 "auto_state": "T"
#             },
#             "min_data_in_leaf": {
#                 "now_value": self.__min_data_in_leaf,
#                 "type": "Int",
#                 "range": [0, MAX_INT],
#                 "auto_state": "T"
#             },
#             "max_leaves": {
#                 "now_value": self.__max_leaves,
#                 "type": "Int",
#                 "range": [1, MAX_INT],
#                 "auto_state": "T"
#             },
#             "l2_leaf_reg": {
#                 "now_value": self.__l2_leaf_reg,
#                 "type": "Float",
#                 "range": [0.01, MAX_FLOAT],
#                 "auto_state": "T"
#             }
#         }

# 二分类CatBoost
BinaryCatBoostClassifierParamtersSpace = {
    'loss_function': {
        'defaults_value': 'Logloss',
        'type': 'String',
        'range': ['Logloss', 'CrossEntropy'],
        'auto_state': 'T'
    },
    'iterations': {
        'defaults_value': 1000,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'Logloss',
        'type': 'String',
        'range': ['Logloss', 'CrossEntropy', 'Precision', 'Recall', 'F1', 'BalancedAccuracy',
                  'BalancedErrorRate', 'MCC',
                  'Accuracy', 'CtrFactor', 'AUC', 'BrierScore', 'HingeLoss', 'ZeroOneLoss', 'Kappa',
                  'WKappa',
                  'LogLikelihoodOfPrediction'],
        'auto_state': 'F'
    },
    'bootstrap_type': {
        'defaults_value': 'Bayesian',
        'type': 'String',
        'range': ['Bayesian', 'Bernoulli', 'MVS', 'No'],
        'auto_state': 'T'
    },
    'leaf_estimation_method': {
        'defaults_value': 'Gradient',
        'type': 'String',
        'range': ['Newton', 'Gradient'],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.03,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'depth': {
        'defaults_value': 6,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_data_in_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'l2_leaf_reg': {
        'defaults_value': 3.0,
        'type': 'Float',
        'range': [0.01, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# 多分类catboost
MultiCatBoostClassifierParamtersSpace = {
    'loss_function': {
        'defaults_value': 'MultiClass',
        'type': 'String',
        'range': ['MultiClass', 'MultiClassOneVsAll'],
        'auto_state': 'T'
    },
    'iterations': {
        'defaults_value': 1000,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'MultiClass',
        'type': 'String',
        'range': ['MultiClass', 'MultiClassOneVsAll', 'Precision', 'Recall', 'F1', 'TotalF1', 'MCC',
                  'Accuracy', 'HingeLoss', 'HammingLoss', 'ZeroOneLoss', 'Kappa', 'WKappa'],
        'auto_state': 'F'
    },
    'bootstrap_type': {
        'defaults_value': 'Bayesian',
        'type': 'String',
        'range': ['Bayesian', 'Bernoulli', 'MVS', 'No'],
        'auto_state': 'T'
    },
    'leaf_estimation_method': {
        'defaults_value': 'Gradient',
        'type': 'String',
        'range': ['Newton', 'Gradient'],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.03,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'depth': {
        'defaults_value': 6,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_data_in_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'l2_leaf_reg': {
        'defaults_value': 3.0,
        'type': 'Float',
        'range': [0.01, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# catboost回归
CatBoostRegressionParamtersSpace = {
    'loss_function': {
        'defaults_value': 'RMSE',
        'type': 'String',
        'range': ['RMSE', 'MAE', 'MAPE', 'Poisson', 'Quantile', 'LogLinQuantile', 'Lq', 'Huber'],
        'auto_state': 'T'
    },
    'iterations': {
        'defaults_value': 1000,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'MultiClass',
        'type': 'String',
        'range': ['MultiClass', 'MultiClassOneVsAll', 'Precision', 'Recall', 'F1', 'TotalF1', 'MCC',
                  'Accuracy', 'HingeLoss', 'HammingLoss', 'ZeroOneLoss', 'Kappa', 'WKappa'],
        'auto_state': 'F'
    },
    'bootstrap_type': {
        'defaults_value': 'Bayesian',
        'type': 'String',
        'range': ['Bayesian', 'Bernoulli', 'MVS', 'No'],
        'auto_state': 'T'
    },
    'leaf_estimation_method': {
        'defaults_value': 'Gradient',
        'type': 'String',
        'range': ['Newton', 'Gradient'],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.03,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'depth': {
        'defaults_value': 6,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_data_in_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'l2_leaf_reg': {
        'defaults_value': 3.0,
        'type': 'Float',
        'range': [0.01, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 二分类随机森林
BinaryRandomForestClassifierParamtersSpace = {
    'oob_score': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'bootstrap': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'criterion': {
        'defaults_value': 'gini',
        'type': 'String',
        'range': ['gini', 'entropy'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 多分类随机森林
MultiRandomForestClassifierParamtersSpace = {
    'oob_score': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'bootstrap': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'criterion': {
        'defaults_value': 'gini',
        'type': 'String',
        'range': ['gini', 'entropy'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 随机森林回归
RandomForestRegressionParamtersSpace = {
    'oob_score': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'bootstrap': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'criterion': {
        'defaults_value': 'mse',
        'type': 'String',
        'range': ['mse', 'mae'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 二分类LightGBM
BinaryLightGBMClassifierParamtersSpace = {
    'objective': {
        'defaults_value': 'binary',
        'type': 'String',
        'range': ['binary'],
        'auto_state': 'F'
    },
    'boosting_type': {
        'defaults_value': 'gbdt',
        'type': 'String',
        'range': ['gbdt', 'dart', 'goss', 'rf'],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'binary_logloss',
        'type': 'String',
        'range': ['binary_logloss', 'binary_error', 'AUC'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_child_samples': {
        'defaults_value': 20,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'num_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_split_gain': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_alpha': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_lambda': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# 多分类LightGBM
MultiLightGBMClassifierParamtersSpace = {
    'objective': {
        'defaults_value': 'multiclass',
        'type': 'String',
        'range': ['multiclass', 'multiclassova'],
        'auto_state': 'F'
    },
    'boosting_type': {
        'defaults_value': 'gbdt',
        'type': 'String',
        'range': ['gbdt', 'dart', 'goss', 'rf'],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'multi_logloss',
        'type': 'String',
        'range': ['multi_logloss', 'multi_error'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_child_samples': {
        'defaults_value': 20,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'num_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_split_gain': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_alpha': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_lambda': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# LightGBM回归
LightGBMRegressionParamtersSpace = {
    'objective': {
        'defaults_value': 'regression',
        'type': 'String',
        'range': ['regression', 'mae', 'huber', 'fair', 'poisson', 'quantile', 'mape', 'gamma', 'tweedie'],
        'auto_state': 'F'
    },
    'boosting_type': {
        'defaults_value': 'gbdt',
        'type': 'String',
        'range': ['gbdt', 'dart', 'goss', 'rf'],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'regression',
        'type': 'String',
        'range': ['regression', 'mae', 'huber', 'fair', 'poisson', 'quantile', 'mape', 'gamma', 'tweedie'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_child_samples': {
        'defaults_value': 20,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'num_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_split_gain': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_alpha': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_lambda': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# 二分类XGBoost
BinaryXGBoostClassifierParamtersSpace = {
    'objective': {
        'defaults_value': 'binary:logistic',
        'type': 'String',
        'range': ['binary:logistic', 'binary:logitraw'],
        'auto_state': 'F'
    },
    'booster': {
        'defaults_value': 'gbtree',
        'type': 'String',
        'range': ['gbtree', 'gblinear', 'dart'],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'logloss',
        'type': 'String',
        'range': ['logloss', 'error', 'auc'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_child_weight': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'num_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'reg_alpha': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_lambda': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# 多分类XGBoost
MultiXGBoostClassifierParamtersSpace = {
    'objective': {
        'defaults_value': 'multi:softmax',
        'type': 'String',
        'range': ['multi:softmax', 'multi:softprob'],
        'auto_state': 'F'
    },
    'booster': {
        'defaults_value': 'gbtree',
        'type': 'String',
        'range': ['gbtree', 'gblinear', 'dart'],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'mlogloss',
        'type': 'String',
        'range': ['mlogloss', 'mlogloss'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_child_weight': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'num_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'reg_alpha': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_lambda': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# XGBoost回归
XGBoostRegressionParamtersSpace = {
    'objective': {
        'defaults_value': 'reg:squarederror',
        'type': 'String',
        'range': ['reg:squarederror', 'reg:squaredlogerror', 'reg:logistic'],
        'auto_state': 'F'
    },
    'booster': {
        'defaults_value': 'gbtree',
        'type': 'String',
        'range': ['gbtree', 'gblinear', 'dart'],
        'auto_state': 'T'
    },
    'eval_metric': {
        'defaults_value': 'rmse',
        'type': 'String',
        'range': ['rmse', 'rmsle', 'mae'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_child_weight': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'num_leaves': {
        'defaults_value': 31,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'reg_alpha': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'reg_lambda': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 二分类SVM
BinarySVMClassifierParamtersSpace = {
    'kernel': {
        'defaults_value': 'rbf',
        'type': 'String',
        'range': ['rbf', 'linear', 'poly', 'sigmoid', 'precomputed'],
        'auto_state': 'T'
    },
    'C': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'tol': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'gamma': {
        'defaults_value': 0.3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}
# SVM回归
SVMRegressionParamtersSpace = {
    'kernel': {
        'defaults_value': 'rbf',
        'type': 'String',
        'range': ['rbf', 'linear', 'poly', 'sigmoid', 'precomputed'],
        'auto_state': 'T'
    },
    'C': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'tol': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'gamma': {
        'defaults_value': 0.3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}

# 二分类GBDT
BinaryGradientBoostingClassifierParamtersSpace = {
    'loss': {
        'defaults_value': 'deviance',
        'type': 'String',
        'range': ['deviance', 'exponential'],
        'auto_state': 'F'
    },
    'criterion': {
        'defaults_value': 'friedman_mse',
        'type': 'String',
        'range': ['friedman_mse', 'mse', 'mae'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'n_iter_no_change': {
        'defaults_value': -1,
        'type': 'Int',
        'range': [-1, MAX_INT],
        'auto_state': 'T'
    },
    'validation_fraction': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 3,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 多分类GBDT
MultiGradientBoostingClassifierParamtersSpace = {
    'loss': {
        'defaults_value': 'deviance',
        'type': 'String',
        'range': ['deviance', 'exponential'],
        'auto_state': 'F'
    },
    'criterion': {
        'defaults_value': 'friedman_mse',
        'type': 'String',
        'range': ['friedman_mse', 'mse', 'mae'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'n_iter_no_change': {
        'defaults_value': -1,
        'type': 'Int',
        'range': [-1, MAX_INT],
        'auto_state': 'T'
    },
    'validation_fraction': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 3,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# GBDT回归
GradientBoostingRegressionParamtersSpace = {
    'loss': {
        'defaults_value': 'ls',
        'type': 'String',
        'range': ['ls', 'lad', 'huber', 'quantile'],
        'auto_state': 'F'
    },
    'criterion': {
        'defaults_value': 'friedman_mse',
        'type': 'String',
        'range': ['friedman_mse', 'mse', 'mae'],
        'auto_state': 'T'
    },
    'n_estimators': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'learning_rate': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'n_iter_no_change': {
        'defaults_value': -1,
        'type': 'Int',
        'range': [-1, MAX_INT],
        'auto_state': 'T'
    },
    'validation_fraction': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 3,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 二分类逻辑回归,penalty_type共有四个不同取值：{'none','l1','l2','elasticnet'},取不同值时对应不同的参数空间
BinaryLogisticRegressionClassifierParamtersSpace = {
    "none": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'none',
            'type': 'String',
            'range': ['none'],
            'auto_state': 'F'
        },
        'solver': {
            'defaults_value': 'lbfgs',
            'type': 'String',
            'range': ['lbfgs', 'newton-cg', 'sag', 'saga'],
            'auto_state': 'T'
        }
    },
    "l1": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'l1',
            'type': 'String',
            'range': ['l1'],
            'auto_state': 'F'
        },
        'l1_reg': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'solver': {
            'defaults_value': 'liblinear',
            'type': 'String',
            'range': ['liblinear', 'saga'],
            'auto_state': 'T'
        }
    },
    "l2": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'l2',
            'type': 'String',
            'range': ['l2'],
            'auto_state': 'F'
        },
        'l2_reg': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'solver': {
            'defaults_value': 'liblinear',
            'type': 'String',
            'range': ['liblinear', 'lbfgs', 'newton-cg', 'sag', 'saga'],
            'auto_state': 'T'
        }
    },
    "elasticnet": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'elasticnet',
            'type': 'String',
            'range': ['elasticnet'],
            'auto_state': 'F'
        },
        'l1_ratio': {
            'defaults_value': 0.5,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        },
        'reg': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'solver': {
            'defaults_value': 'saga',
            'type': 'String',
            'range': ['saga'],
            'auto_state': 'T'
        }
    }
}

# 多分类逻辑回归，,penalty_type共有四个不同取值：{'none','l1','l2','elasticnet'},取不同值时对应不同的参数空间
MultiLogisticRegressionClassifierParamtersSpace = {
    "none": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'none',
            'type': 'String',
            'range': ['none'],
            'auto_state': 'F'
        },
        'solver': {
            'defaults_value': 'lbfgs',
            'type': 'String',
            'range': ['lbfgs', 'newton-cg', 'sag', 'saga'],
            'auto_state': 'T'
        }
    },
    "l1": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'l1',
            'type': 'String',
            'range': ['l1'],
            'auto_state': 'F'
        },
        'l1_reg': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'solver': {
            'defaults_value': 'liblinear',
            'type': 'String',
            'range': ['liblinear', 'saga'],
            'auto_state': 'T'
        }
    },
    "l2": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'l2',
            'type': 'String',
            'range': ['l2'],
            'auto_state': 'F'
        },
        'l2_reg': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'solver': {
            'defaults_value': 'liblinear',
            'type': 'String',
            'range': ['liblinear', 'lbfgs', 'newton-cg', 'sag', 'saga'],
            'auto_state': 'T'
        }
    },
    "elasticnet": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'penalty_type': {
            'defaults_value': 'elasticnet',
            'type': 'String',
            'range': ['elasticnet'],
            'auto_state': 'F'
        },
        'l1_ratio': {
            'defaults_value': 0.5,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        },
        'reg': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'solver': {
            'defaults_value': 'saga',
            'type': 'String',
            'range': ['saga'],
            'auto_state': 'T'
        }
    }
}

# 二分类朴素贝叶斯
# model_type该参数用于指定惩罚项类型，可选取：{‘Gaussian’, ‘Bernoulli’, ‘Multinomial’,‘ComplementNB’}
# 其中各可取值的含义如下：
# ‘Gaussian’：高斯朴素贝叶斯
# ‘Bernoulli’：多元伯努利模型
# ‘Multinomial’：多元模型
# ‘ComplementNB’：Rennie et al. (2003)
# 不同取值对应不同的参数空间

BinaryNaiveBayesClassifierParamtersSpace = {
    "Gaussian": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'var_smoothing': {
            'defaults_value': 1e-9,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        }
    },
    "Bernoulli": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'alpha': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'binarize': {
            'defaults_value': 0.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        }
    },
    "Multinomial": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'alpha': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        }
    },
    "ComplementNB": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'alpha': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'norm': {
            'defaults_value': '0',
            'type': 'String',
            'range': ['0', '1'],
            'auto_state': 'T'
        }
    }
}

# 多分类朴素贝叶斯
# model_type该参数用于指定惩罚项类型，可选取：{‘Gaussian’, ‘Bernoulli’, ‘Multinomial’,‘ComplementNB’}
# 其中各可取值的含义如下：
# ‘Gaussian’：高斯朴素贝叶斯
# ‘Bernoulli’：多元伯努利模型
# ‘Multinomial’：多元模型
# ‘ComplementNB’：Rennie et al. (2003)
# 不同取值对应不同的参数空间

MultiNaiveBayesClassifierParamtersSpace = {
    "Gaussian": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'var_smoothing': {
            'defaults_value': 1e-9,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        }
    },
    "Bernoulli": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'alpha': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'binarize': {
            'defaults_value': 0.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        }
    },
    "Multinomial": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'alpha': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        }
    },
    "ComplementNB": {
        'model_type': {
            'defaults_value': 'Gaussian',
            'type': 'String',
            'range': ['Gaussian'],
            'auto_state': 'F'
        },
        'alpha': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'norm': {
            'defaults_value': '0',
            'type': 'String',
            'range': ['0', '1'],
            'auto_state': 'T'
        }
    }
}
# 广义线性回归，model_type用于指定具体的算法，
# 可选取：{‘Linear’, ‘Lasso’, ‘Ridge’, ‘ElasticNet’}
# 其中各可取值的含义如下：
# ‘Linear’：最小二乘回归
# ‘Lasso’：含L1正则项的Lasso回归
# ‘Ridge’：含L2正则项的Ridge回归
# ‘ElasticNet’：含L1和L2正则项的ElasticNet回归

GeneralizedLinearRegressionParamtersSpace = {
    "Linear": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'normalize': {
            'defaults_value': '0',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'Linear',
            'type': 'String',
            'range': ['Linear'],
            'auto_state': 'F'
        }
    },
    "Lasso": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'normalize': {
            'defaults_value': '0',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'Lasso',
            'type': 'String',
            'range': ['Lasso'],
            'auto_state': 'F'
        },
        'lasso_l1': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        }
    },
    "Ridge": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'normalize': {
            'defaults_value': '0',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'Ridge',
            'type': 'String',
            'range': ['Ridge'],
            'auto_state': 'F'
        },
        'ridge_l2': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        },
        'solver': {
            'defaults_value': 'auto',
            'type': 'String',
            'range': ['auto', 'svd', 'cholesky', 'lsqr', 'sparse_cg', 'sag', 'saga'],
            'auto_state': 'T'
        }
    },
    "ElasticNet": {
        'fit_intercept': {
            'defaults_value': '1',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'normalize': {
            'defaults_value': '0',
            'type': 'String',
            'range': ['1', '0'],
            'auto_state': 'F'
        },
        'max_iter': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'ElasticNet',
            'type': 'String',
            'range': ['ElasticNet'],
            'auto_state': 'F'
        },
        'elasticnet_l1': {
            'defaults_value': 0.5,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        },
        'elasticnet_l2': {
            'defaults_value': 0.5,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        }
    }
}

# 广义KMeans聚类，model_type用于指定具体的算法，
# 可选取：{‘KMeans’, ‘MiniBatchKMeans’, ‘KModes’, ‘KPrototypes’, ‘FuzzyCMeans’}
# 其中各可取值的含义如下：
# ‘KMeans’：Kmeans聚类算法，适用于连续变量
# ‘MiniBatchKMeans’：加入批处理的Kmeans聚类算法，适用于连续变量
# ‘KModes’：KMeans的一种扩展，适用于离散变量
# ‘KPrototypes’: KMeans和KModes的结合，解决同时有离散变量和连续变量
# ‘FuzzyCMeans’： CMeans的一种扩展，适用于连续变量，并支持椭球型聚类

ExpandKMeansClusterParamtersSpace = {
    "KMeans": {
        'n_clusters': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_init': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'max_iter': {
            'defaults_value': 300,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'KMeans',
            'type': 'String',
            'range': ['KMeans'],
            'auto_state': 'F'
        },
        'init': {
            'defaults_value': 'k-means++',
            'type': 'String',
            'range': ['k-means++', 'random'],
            'auto_state': 'T'
        },
        'algorithm': {
            'defaults_value': 'auto',
            'type': 'String',
            'range': ['auto', 'full', 'elkan'],
            'auto_state': 'T'
        }
    },
    "MiniBatchKMeans": {
        'n_clusters': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_init': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'max_iter': {
            'defaults_value': 300,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'MiniBatchKMeans',
            'type': 'String',
            'range': ['MiniBatchKMeans'],
            'auto_state': 'F'
        },
        'init': {
            'defaults_value': 'k-means++',
            'type': 'String',
            'range': ['k-means++', 'random'],
            'auto_state': 'T'
        },
        'batch_size': {
            'defaults_value': 300,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        }
    },
    "KModes": {
        'n_clusters': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_init': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'max_iter': {
            'defaults_value': 300,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'KModes',
            'type': 'String',
            'range': ['KModes'],
            'auto_state': 'F'
        },
        'init': {
            'defaults_value': 'Cao',
            'type': 'String',
            'range': ['Cao', 'Huang', 'random'],
            'auto_state': 'T'
        },
        'cat_dissim': {
            'defaults_value': 'matching_dissim',
            'type': 'String',
            'range': ['matching_dissim', 'ng_dissim'],
            'auto_state': 'T'
        }
    },
    "KPrototypes": {
        'n_clusters': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_init': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'max_iter': {
            'defaults_value': 300,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'KPrototypes',
            'type': 'String',
            'range': ['KPrototypes'],
            'auto_state': 'F'
        },
        'init': {
            'defaults_value': 'Cao',
            'type': 'String',
            'range': ['Cao', 'Huang', 'random'],
            'auto_state': 'T'
        },
        'cat_dissim': {
            'defaults_value': 'matching_dissim',
            'type': 'String',
            'range': ['matching_dissim', 'ng_dissim'],
            'auto_state': 'T'
        },
        'num_dissim': {
            'defaults_value': 'euclidean_dissim',
            'type': 'String',
            'range': ['euclidean_dissim'],
            'auto_state': 'F'
        },
        'gamma': {
            'defaults_value': 0.5,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        }
    },
    "FuzzyCMeans": {
        'n_clusters': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_init': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'max_iter': {
            'defaults_value': 300,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'model_type': {
            'defaults_value': 'FuzzyCMeans',
            'type': 'String',
            'range': ['FuzzyCMeans'],
            'auto_state': 'F'
        },
        'initialization': {
            'defaults_value': 'random',
            'type': 'String',
            'range': ['random', 'probabilistic'],
            'auto_state': 'T'
        },
        'metric': {
            'defaults_value': 'euclidean',
            'type': 'String',
            'range': ['euclidean', 'cityblock'],
            'auto_state': 'T'
        },
        'm': {
            'defaults_value': 2,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        }
    },

}

# 均值漂移聚类
MeanShiftClusterParamtersSpace = {
    'bandwidth': {
        'defaults_value': -1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'bin_seeding': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'min_bin_freq': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'cluster_all': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['0', '1'],
        'auto_state': 'T'
    },
    'n_jobs': {
        'defaults_value': -1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}

# 谱聚类
SpectralClusterParamtersSpace = {
    'kmeans': {
        'n_clusters': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [1, MAX_INT],
            'auto_state': 'T'
        },
        'eigen_solver': {
            'defaults_value': 'None',
            'type': 'String',
            'range': ['None', 'arpack', 'lobpcg', 'amg'],
            'auto_state': 'T'
        },
        'assign_labels': {
            'defaults_value': 'kmeans',
            'type': 'String',
            'range': ['kmeans'],
            'auto_state': 'F'
        },
        'gamma': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'affinity': {
            'defaults_value': 'rbf',
            'type': 'String',
            'range': ['rbf', 'nearest_neighbors', 'precomputed'],
            'auto_state': 'T'
        },
        'n_neighbors': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_jobs': {
            'defaults_value': -1,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'random_state': {
            'defaults_value': -1,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_init': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        }
    },
    'discretize': {
        'n_clusters': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [1, MAX_INT],
            'auto_state': 'T'
        },
        'eigen_solver': {
            'defaults_value': 'None',
            'type': 'String',
            'range': ['None', 'arpack', 'lobpcg', 'amg'],
            'auto_state': 'T'
        },
        'assign_labels': {
            'defaults_value': 'discretize',
            'type': 'String',
            'range': ['discretize'],
            'auto_state': 'F'
        },
        'gamma': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0, MAX_FLOAT],
            'auto_state': 'T'
        },
        'affinity': {
            'defaults_value': 'rbf',
            'type': 'String',
            'range': ['rbf', 'nearest_neighbors', 'precomputed'],
            'auto_state': 'T'
        },
        'n_neighbors': {
            'defaults_value': 10,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
        'n_jobs': {
            'defaults_value': -1,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        }
    }
}

# AP聚类
AffinityPropagationClusterParamtersSpace = {
    'affinity': {
        'defaults_value': 'euclidean',
        'type': 'String',
        'range': ['euclidean', 'precomputed'],
        'auto_state': 'T'
    },
    'convergence_iter': {
        'defaults_value': 15,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 200,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'damping': {
        'defaults_value': 0.5,
        'type': 'Float',
        'range': [0.5, 1.0],
        'auto_state': 'T'
    }
}

# DBSCAN聚类
DBSCANClusterParamtersSpace = {
    'metric': {
        'defaults_value': 'euclidean',
        'type': 'String',
        'range': ['euclidean', 'precomputed'],
        'auto_state': 'T'
    },
    'algorithm': {
        'defaults_value': 'auto',
        'type': 'String',
        'range': ['auto', 'ball_tree', 'kd_tree', 'brute'],
        'auto_state': 'T'
    },
    'leaf_size': {
        'defaults_value': 30,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'eps': {
        'defaults_value': 0.5,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'n_jobs': {
        'defaults_value': -1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}

# Birch聚类
BirchClusterParamtersSpace = {
    'copy': {
        'defaults_value': '1',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'T'
    },
    'compute_labels': {
        'defaults_value': '1',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'T'
    },
    'n_clusters': {
        'defaults_value': 3,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'threshold': {
        'defaults_value': 0.5,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'branching_factor': {
        'defaults_value': 50,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}

# Agglomerative聚类
AgglomerativeClusterParamtersSpace = {
    'affinity': {
        'defaults_value': 'euclidean',
        'type': 'String',
        'range': ['euclidean', 'l1', 'l2', 'manhattan', 'cosine'],
        'auto_state': 'T'
    },
    'linkage': {
        'defaults_value': '1',
        'type': 'String',
        'range': ['ward', 'complete', 'average', 'single'],
        'auto_state': 'T'
    },
    'n_clusters': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}
# 最小二乘回归
LeastSquaresRegressionParamtersSpace = {
    'fit_intercept': {
        'defaults_value': '1',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    },
    'normalize': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    }
}

# Lasso回归
LassoRegressionParamtersSpace = {
    'fit_intercept': {
        'defaults_value': '1',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    },
    'normalize': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    },
    'max_iter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'lasso_l1': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    }
}

# 岭回归
RidgeRegressionParamtersSpace = {
    'fit_intercept': {
        'defaults_value': '1',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    },
    'normalize': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    },
    'max_iter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'ridge_l2': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    }
}

# ElasticNet回归
ElasticNetRegressionParamtersSpace = {
    'fit_intercept': {
        'defaults_value': '1',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    },
    'normalize': {
        'defaults_value': '0',
        'type': 'String',
        'range': ['1', '0'],
        'auto_state': 'F'
    },
    'max_iter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'elasticnet_l1': {
        'defaults_value': 0.5,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    },
    'elasticnet_l2': {
        'defaults_value': 0.5,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    }
}

# FistaWithHalf回归
FistaWithHalfRegressionParamtersSpace = {
    'maxIter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tolerance': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'eta': {
        'defaults_value': 0.95,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'lamb': {
        'defaults_value': 0.9,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# FistaWithElastic回归
FistaWithElasticRegressionParamtersSpace = {
    'maxIter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tolerance': {
        'defaults_value': 1e-8,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'alpha': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    },
    'step': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'lamb': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# FistaWithLinear线性回归
FistaLinearRegressionParamtersSpace = {
    'maxIter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tolerance': {
        'defaults_value': 1e-10,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'step': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'lamb': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'key': {
        'defaults_value': "L1/2",
        'type': 'String',
        'range': ["L1/2", "ElasticNet"],
        'auto_state': 'T'
    },
    'alpha': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    }
}

# AdmmWithHalf回归
AdmmWithHalfRegressionParamtersSpace = {
    'maxIter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tolerance': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'alpha': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    },
    'beta': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'u': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'lamb': {
        'defaults_value': 1e-6,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# AdmmWithElastic回归
AdmmWithElastiRegressionParamtersSpace = {
    'maxIter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tolerance': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'alpha': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    },
    'beta': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'u': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'lamb': {
        'defaults_value': 1e-6,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# AdmmWithLinear回归
AdmmWithLinearRegressionParamtersSpace = {
    'maxIter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tolerance': {
        'defaults_value': 1e-10,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'key': {
        'defaults_value': "L1/2",
        'type': 'String',
        'range': ["L1/2", "ElasticNet"],
        'auto_state': 'T'
    },
    'alpha': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    },
    'beta': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'step': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'lamb': {
        'defaults_value': 0.1,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# MogLinear回归
MogLinearRegressionParamtersSpace = {
    'k': {
            'defaults_value': 3,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
    'nlambda': {
            'defaults_value': 5,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
    'nfold': {
            'defaults_value': 8,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
    'maxIter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tol': {
        'defaults_value': 1e-4,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'rho': {
            'defaults_value': 1.0,
            'type': 'Float',
            'range': [0.0, MAX_FLOAT],
            'auto_state': 'T'
        },
    'key': {
        'defaults_value': "RSS",
        'type': 'String',
        'range': ["RSS", "BIC"],
        'auto_state': 'T'
    }
}

# RsBartRegression回归
RsBartRegressionParamtersSpace = {

    'B': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'r': {
            'defaults_value': 0.5,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        },
    'numtree': {
                'defaults_value': 50,
                'type': 'Int',
                'range': [0, MAX_INT],
                'auto_state': 'T'
            },
    'numburn': {
                    'defaults_value': 250,
                    'type': 'Int',
                    'range': [0, MAX_INT],
                    'auto_state': 'T'
                },
    'numiterafterburn': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'alpha': {
        'defaults_value': 0.95,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'beta': {
        'defaults_value': 2,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'k': {
        'defaults_value': 2,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'q': {
        'defaults_value': 0.9,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'nu': {
        'defaults_value': 3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }

}

# ELMOLSLinear回归
ELMOLSRegressionParamtersSpace = {
    'L': {
            'defaults_value': 100,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        },
    'tol': {
        'defaults_value': 1e-5,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'optimal': {
        'defaults_value': "MSE",
        'type': 'String',
        'range': ["MSE", "Corr"],
        'auto_state': 'T'
    }
}


# 模糊KMeans
FuzzyCMeansClusterParamtersSpace = {
    'n_clusters': {
        'defaults_value': 8,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'n_init': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 300,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'initialization': {
        'defaults_value': 'random',
        'type': 'String',
        'range': ['random', 'probabilistic'],
        'auto_state': 'T'
    },
    'metric': {
        'defaults_value': 'euclidean',
        'type': 'String',
        'range': ['euclidean', 'cityblock'],
        'auto_state': 'T'
    },
    'm': {
        'defaults_value': 2,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }

}

# KMeans算法
KMeansClusterParamtersSpace = {

    'n_clusters': {
        'defaults_value': 8,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'n_init': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 300,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'init': {
        'defaults_value': 'k-means++',
        'type': 'String',
        'range': ['k-means++', 'random'],
        'auto_state': 'T'
    },
    'algorithm': {
        'defaults_value': 'auto',
        'type': 'String',
        'range': ['auto', 'full', 'elkan'],
        'auto_state': 'T'
    }
}

# MiniBatch聚类
MiniBatchKMeansClusterParamtersSpace = {
    'n_clusters': {
        'defaults_value': 8,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'n_init': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 300,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'model_type': {
        'defaults_value': 'MiniBatchKMeans',
        'type': 'String',
        'range': ['MiniBatchKMeans'],
        'auto_state': 'F'
    },
    'init': {
        'defaults_value': 'k-means++',
        'type': 'String',
        'range': ['k-means++', 'random'],
        'auto_state': 'T'
    },
    'batch_size': {
        'defaults_value': 300,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    }
}

# KModes聚类
KModesClusterParamtersSpace = {
    'n_clusters': {
        'defaults_value': 8,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'n_init': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 300,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'model_type': {
        'defaults_value': 'KModes',
        'type': 'String',
        'range': ['KModes'],
        'auto_state': 'F'
    },
    'init': {
        'defaults_value': 'Cao',
        'type': 'String',
        'range': ['Cao', 'Huang', 'random'],
        'auto_state': 'T'
    },
    'cat_dissim': {
        'defaults_value': 'matching_dissim',
        'type': 'String',
        'range': ['matching_dissim', 'ng_dissim'],
        'auto_state': 'T'
    }

}

# KPrototypesCluster 聚类
KPrototypesClusterParamtersSpace = {
    'n_clusters': {
        'defaults_value': 8,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'n_init': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 300,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'model_type': {
        'defaults_value': 'KPrototypes',
        'type': 'String',
        'range': ['KPrototypes'],
        'auto_state': 'F'
    },
    'init': {
        'defaults_value': 'Cao',
        'type': 'String',
        'range': ['Cao', 'Huang', 'random'],
        'auto_state': 'T'
    },
    'cat_dissim': {
        'defaults_value': 'matching_dissim',
        'type': 'String',
        'range': ['matching_dissim', 'ng_dissim'],
        'auto_state': 'T'
    },
    'num_dissim': {
        'defaults_value': 'euclidean_dissim',
        'type': 'String',
        'range': ['euclidean_dissim'],
        'auto_state': 'F'
    },
    'gamma': {
        'defaults_value': 0.5,
        'type': 'Float',
        'range': [0.0, 1.0],
        'auto_state': 'T'
    }
}
# Kernel回归
KernelRidgeRegressionParamtersSpace = {
    'alpha': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'kernel': {
        'defaults_value': 'linear',
        'type': 'String',
        'range': ['rbf', 'linear', 'poly', 'sigmoid', 'laplacian', 'cosine', 'chi2', 'additive_chi2'],
        'auto_state': 'T'
    },
    'gamma': {
        'defaults_value': 'None',
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'degree': {
        'defaults_value': 3.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    ''
    '': {
        'defaults_value': 1.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# 二分类gcforest
BinaryGCForestClassifierParamtersSpace = {}
# 多分类gcforest
MultiGCForestClassifierParamtersSpace = {}

# 二分类决策树
BinaryDecisionTreeClassifierParamtersSpace = {
    'splitter': {
        'defaults_value': 'best',
        'type': 'String',
        'range': ['best', 'random'],
        'auto_state': 'T'
    },
    'max_features': {
        'defaults_value': 'auto',
        'type': 'String',
        'range': ['auto', 'sqrt', 'log2'],
        'auto_state': 'T'
    },
    'criterion': {
        'defaults_value': 'gini',
        'type': 'String',
        'range': ['gini', 'entropy'],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# 多分类决策树
MultiDecisionTreeClassifierParamtersSpace = {
    'splitter': {
        'defaults_value': 'best',
        'type': 'String',
        'range': ['best', 'random'],
        'auto_state': 'T'
    },
    'max_features': {
        'defaults_value': 'auto',
        'type': 'String',
        'range': ['auto', 'sqrt', 'log2'],
        'auto_state': 'T'
    },
    'criterion': {
        'defaults_value': 'gini',
        'type': 'String',
        'range': ['gini', 'entropy'],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# 回归决策树
DecisionTreeRegressionParamtersSpace = {
    'splitter': {
        'defaults_value': 'best',
        'type': 'String',
        'range': ['best', 'random'],
        'auto_state': 'T'
    },
    'max_features': {
        'defaults_value': 'auto',
        'type': 'String',
        'range': ['auto', 'sqrt', 'log2'],
        'auto_state': 'T'
    },
    'criterion': {
        'defaults_value': 'mse',
        'type': 'String',
        'range': ['mse', 'friedman_mse'],
        'auto_state': 'T'
    },
    'max_depth': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_split': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_samples_leaf': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'min_impurity_decrease': {
        'defaults_value': 0.0,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'min_impurity_split': {
        'defaults_value': 1e-7,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# 混合高斯
GMMClusterParamtersSpace = {
    'n_components': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'covariance_type': {
        'defaults_value': 'full',
        'type': 'String',
        'range': ['full', 'tied', 'diag', 'spherical'],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'tol': {
        'defaults_value': 0.001,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'init_params': {
        'defaults_value': 'kmeans',
        'type': 'String',
        'range': ['kmeans', 'random'],
        'auto_state': 'T'
    },
    'random_state': {
        'defaults_value': 1234,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}
# 二分K均值
BisectingKMeansClusterParamtersSpace = {
    'k': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'epochs': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'max_iter': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    }
}
# 幂迭代聚类
PICClusterParamtersSpace = {
    'k': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'tol': {
        'defaults_value': 1e-3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}

# WFC聚类
WFCClusterParamtersSpace = {

}
# input_size: 2,
# hidden_size: 4,
# num_layers: 2,
# output_size: 1,
# loss_function: "MSELoss",
# optimizer: "Adam",
# lr: 0.01,
# epoch: 1000
# LSTM
LSTMParamtersSpace = {
    'input_size': {
        'defaults_value': 2,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'hidden_size': {
        'defaults_value': 4,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'num_layers': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'output_size': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    },
    'loss_function': {
        'defaults_value': 'MSELoss',
        'type': 'String',
        'range': ['MSELoss'],
        'auto_state': 'T'
    },
    'optimizer': {
        'defaults_value': 'Adam',
        'type': 'String',
        'range': ['Adam', 'SGD'],
        'auto_state': 'T'
    },
    'lr': {
        'defaults_value': 1e-2,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'epoch': {
        'defaults_value': 1000,
        'type': 'Int',
        'range': [1, MAX_INT],
        'auto_state': 'T'
    }
}

# 线性自回归
AutoRegressionWithSparseLinearParamtersSpace = {

    'p': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'key': {
        'defaults_value': "L1/2",
        'type': 'String',
        'range': ["L1/2", "L1"],
        'auto_state': 'T'
    }

}

# 非线性滤波自回归
AutoRegressionWithNonLinearFilterParamtersSpace = {
    'tau': {
        'defaults_value': 6,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'm': {
        'defaults_value': 6,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'p': {
        'defaults_value': 5,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'key': {
        'defaults_value': "L1/2",
        'type': 'String',
        'range': ["L1/2", "L1"],
        'auto_state': 'T'
    }

}

# ARIMA 时间序列自回归
ARIMAParamtersSpace = {

    'p': {
        'defaults_value': 4,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'd': {
        'defaults_value': 0,
        'type': 'Int',
        'range': [0, 10],
        'auto_state': 'T'
    },
    'q': {
        'defaults_value': 0,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },

    'method': {
        'defaults_value': "css-mle",
        'type': 'String',
        'range': ["css-mle", "mle","css"],
        'auto_state': 'T'
    },
    'trend': {
            'defaults_value': "c",
            'type': 'String',
            'range': ["c", "nc"],
            'auto_state': 'T'
        },
    'solver': {
        'defaults_value': "lbfgs",
        'type': 'String',
        'range': ["lbfgs", "bfgs","newton","nm","cg","ncg","powell"],
        'auto_state': 'T'
    },
    'maxiter': {
            'defaults_value': 500,
            'type': 'Int',
            'range': [0, MAX_INT],
            'auto_state': 'T'
        }
}
# BinaryRsBartClassifier二分类
BinaryRsBartClassifierParamtersSpace = {

    'B': {
        'defaults_value': 10,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'r': {
            'defaults_value': 0.5,
            'type': 'Float',
            'range': [0.0, 1.0],
            'auto_state': 'T'
        },
    'numtree': {
                'defaults_value': 50,
                'type': 'Int',
                'range': [0, MAX_INT],
                'auto_state': 'T'
            },
    'numburn': {
                    'defaults_value': 250,
                    'type': 'Int',
                    'range': [0, MAX_INT],
                    'auto_state': 'T'
                },
    'numiterafterburn': {
        'defaults_value': 100,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'alpha': {
        'defaults_value': 0.95,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'beta': {
        'defaults_value': 2,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'k': {
        'defaults_value': 2,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'q': {
        'defaults_value': 0.9,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    },
    'nu': {
        'defaults_value': 3,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }

}

# BinaryVBVSClassifier二分类
BinaryVBVSClassifierParamtersSpace = {

    'nrho': {
        'defaults_value': 1,
        'type': 'Int',
        'range': [0, MAX_INT],
        'auto_state': 'T'
    },
    'rhomin': {
            'defaults_value': -10,
            'type': 'Float',
            'range': [MIN_FLOAT, MAX_FLOAT],
            'auto_state': 'T'
        },
    'rhomax': {
                'defaults_value': 10,
                'type': 'Float',
                'range': [MIN_FLOAT, MAX_FLOAT],
                'auto_state': 'T'
            },
    'optimal': {
                    'defaults_value': 'BIC',
                    'type': 'String',
                    'range': ['BIC', 'VBIC', 'ELBO'],
                    'auto_state': 'T'
                },
    'maxiter': {
                    'defaults_value': 50,
                    'type': 'Int',
                    'range': [0, MAX_INT],
                    'auto_state': 'T'
                },
    'tol': {
        'defaults_value': 0.001,
        'type': 'Float',
        'range': [0.0, MAX_FLOAT],
        'auto_state': 'T'
    }
}
# BinarySPLBoost 二分类
BinarySPLBoostClassifierParamtersSpace = {}