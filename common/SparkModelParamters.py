#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : ModelParamters.py
# @Author: liu_huan
# @Date  : 2019/6/29
# @Desc  : 模型参数的定义

from common.ConstVariables import *

# 二分类随机森林
BinaryRandomForestClassifierParamtersSpace = {
            'featureSubsetStrategy': {
                'defaults_value': 'auto',
                'type': 'String',
                'range': ['auto','all','onethird','sqrt','log2'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'impurity': {
                'defaults_value': 'gini',
                'type': 'String',
                'range': ['gini', 'entropy'],
                'auto_state': 'T'
            },
            'numTrees': {
                'defaults_value': 20,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'subsamplingRate': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 多分类随机森林
MultiRandomForestClassifierParamtersSpace = {
            'featureSubsetStrategy': {
                'defaults_value': 'auto',
                'type': 'String',
                'range': ['auto','all','onethird','sqrt','log2'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'impurity': {
                'defaults_value':'gini',
                'type': 'String',
                'range': ['gini', 'entropy'],
                'auto_state': 'T'
            },
            'numTrees': {
                'defaults_value': 20,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'subsamplingRate': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }
# 随机森林回归
RandomForestRegressionParamtersSpace = {
            'featureSubsetStrategy': {
                'defaults_value': 'auto',
                'type': 'String',
                'range': ['auto','all','onethird','sqrt','log2'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'impurity': {
                'defaults_value':'variance',
                'type': 'String',
                'range': ['variance'],
                'auto_state': 'T'
            },
            'numTrees': {
                'defaults_value': 20,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'subsamplingRate': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 二分类决策树
BinaryDecisionTreeClassifierParamtersSpace = {
            'impurity': {
                'defaults_value':'gini',
                'type': 'String',
                'range': ['gini', 'entropy'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 多分类决策树
MultiDecisionTreeClassifierParamtersSpace = {
            'impurity': {
                'defaults_value':'gini',
                'type': 'String',
                'range': ['gini', 'entropy'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }


# 决策树回归
DecisionTreeRegressionParamtersSpace = {
            'impurity': {
                'defaults_value':'variance',
                'type': 'String',
                'range': ['variance'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 二分类逻辑回归
BinaryLogisticRegressionClassifierParamtersSpace = {
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'standardization': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'family': {
                'defaults_value':'auto',
                'type': 'String',
                'range': ['auto', 'binomial', 'multinomial'],
                'auto_state': 'T'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'elasticNetParam': {
                'defaults_value': 0.5,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'threshold': {
                'defaults_value': 0.5,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 多分类逻辑回归
MultiLogisticRegressionClassifierParamtersSpace = {
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'standardization': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'family': {
                'defaults_value':'auto',
                'type': 'String',
                'range': ['auto', 'binomial', 'multinomial'],
                'auto_state': 'T'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'elasticNetParam': {
                'defaults_value': 0.5,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 二分类SVM
BinarySVMClassifierParamtersSpace = {
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'standardization': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'threshold': {
                'defaults_value': 0.5,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 二分类朴素贝叶斯
BinaryNaiveBayesClassifierParamtersSpace = {
            'modelType': {
                'defaults_value':'multinomial',
                'type': 'String',
                'range': ['multinomial', 'bernoulli'],
                'auto_state': 'T'
            },
            'smoothing': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 多分类朴素贝叶斯
MultiNaiveBayesClassifierParamtersSpace = {
            'modelType': {
                'defaults_value':'multinomial',
                'type': 'String',
                'range': ['multinomial', 'bernoulli'],
                'auto_state': 'T'
            },
            'smoothing': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 二分类GBDT
BinaryGradientBoostingClassifierParamtersSpace = {
            'featureSubsetStrategy': {
                'defaults_value': 'auto',
                'type': 'String',
                'range': ['auto','all','onethird','sqrt','log2'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'lossType': {
                'defaults_value': 'logistic',
                'type': 'String',
                'range': ['logistic'],
                'auto_state': 'F'
            },
            'impurity': {
                'defaults_value': 'gini',
                'type': 'String',
                'range': ['gini', 'entropy'],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'seed': {
                'defaults_value': 1234,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# GBDT回归
GradientBoostingRegressionParamtersSpace = {
            'featureSubsetStrategy': {
                'defaults_value': 'auto',
                'type': 'String',
                'range': ['auto','all','onethird','sqrt','log2'],
                'auto_state': 'T'
            },
            'maxBins': {
                'defaults_value': 32,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'lossType': {
                'defaults_value': 'squared',
                'type': 'String',
                'range': ['squared', 'absolute'],
                'auto_state': 'T'
            },
            'impurity': {
                'defaults_value': 'variance',
                'type': 'String',
                'range': ['variance'],
                'auto_state': 'F'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'seed': {
                'defaults_value': 1234,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'maxDepth': {
                'defaults_value': 5,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInstancesPerNode': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'minInfoGain': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 二分类XGBoost
BinaryXGBoostClassifierParamtersSpace = {
            'objective': {
                'defaults_value': 'binary:logistic',
                'type': 'String',
                'range': ['binary:logistic','binary:logitraw'],
                'auto_state': 'T'
            },
            'eval_metric': {
                'defaults_value': 'logloss',
                'type': 'String',
                'range': ['logloss', 'error'],
                'auto_state': 'T'
            },
            'eta': {
                'defaults_value': 0.3,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'num_round': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'subsample': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'max_depth': {
                'defaults_value': 6,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'min_child_weight': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'alpha': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'lambda': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'gamma': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 多分类XGBoost
MultiXGBoostClassifierParamtersSpace = {
            'objective': {
                'defaults_value': 'multi:softmax',
                'type': 'String',
                'range': ['multi:softmax','multi:softprob'],
                'auto_state': 'T'
            },
            'eval_metric': {
                'defaults_value': 'mlogloss',
                'type': 'String',
                'range': ['mlogloss', 'merror'],
                'auto_state': 'T'
            },
            'eta': {
                'defaults_value': 0.3,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'num_round': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'num_class': {
                'defaults_value': '',
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'F'
            },
            'subsample': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'max_depth': {
                'defaults_value': 6,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'min_child_weight': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'alpha': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'lambda': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'gamma': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# XGBoost回归
XGBoostRegressionParamtersSpace = {
            'objective': {
                'defaults_value': 'reg:squarederror',
                'type': 'String',
                'range': ['reg:squarederror', 'reg:squaredlogerror', 'reg:logistic'],
                'auto_state': 'T'
            },
            'eval_metric': {
                'defaults_value': 'rmse',
                'type': 'String',
                'range': ['rmse', 'rmsle', 'mae'],
                'auto_state': 'T'
            },
            'eta': {
                'defaults_value': 0.3,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'num_round': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'subsample': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'max_depth': {
                'defaults_value': 6,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'min_child_weight': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'alpha': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'lambda': {
                'defaults_value': 1.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'gamma': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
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
            'learning_rate': {
                'defaults_value': 0.1,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'n_estimators': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'max_depth': {
                'defaults_value': 6,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'min_sum_hessian_in_leaf': {
                'defaults_value': 0.001,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'num_leaves': {
                'defaults_value': 31,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'lambda_l1': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'lambda_l2': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 多分类LightGBM
MultiLightGBMClassifierParamtersSpace = {
            'objective': {
                'defaults_value': 'multiclass',
                'type': 'String',
                'range': ['multiclass', 'multiclassova'],
                'auto_state': 'T'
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
            'learning_rate': {
                'defaults_value': 0.1,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'n_estimators': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'max_depth': {
                'defaults_value': 6,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'min_sum_hessian_in_leaf': {
                'defaults_value': 0.001,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'num_leaves': {
                'defaults_value': 31,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'lambda_l1': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'lambda_l2': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# LightGBM回归
LightGBMRegressionParamtersSpace = {
            'objective': {
                'defaults_value': 'regression',
                'type': 'String',
                'range': ['regression', 'mae', 'huber', 'fair', 'poisson', 'quantile', 'mape', 'gamma', 'tweedie'],
                'auto_state': 'T'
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
            'learning_rate': {
                'defaults_value': 0.1,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'n_estimators': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'max_depth': {
                'defaults_value': 6,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'min_sum_hessian_in_leaf': {
                'defaults_value': 0.001,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'num_leaves': {
                'defaults_value': 31,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'lambda_l1': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'lambda_l2': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 线性回归
LinearRegressionParamtersSpace = {
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'standardization': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'loss': {
                'defaults_value':'squaredError',
                'type': 'String',
                'range': ['squaredError', 'huber'],
                'auto_state': 'T'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'elasticNetParam': {
                'defaults_value': 0.5,
                'type': 'Float',
                'range': [0.0, 1.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'solver': {
                'defaults_value':'auto',
                'type': 'String',
                'range': ['auto', 'l-bfgs', 'normal'],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 广义线性回归
GeneralizedLinearRegressionParamtersSpace = {
    'gaussian':{
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'family': {
                'defaults_value':'gaussian',
                'type': 'String',
                'range': ['gaussian'],
                'auto_state': 'F'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'solver': {
                'defaults_value':'irls',
                'type': 'String',
                'range': ['irls'],
                'auto_state': 'F'
            },
            'link': {
                'defaults_value': 'identity',
                'type': 'String',
                'range': ['identity', 'log', 'inverse'],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
    },
    'binomial':{
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'family': {
                'defaults_value':'gaussian',
                'type': 'String',
                'range': ['gaussian'],
                'auto_state': 'F'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'solver': {
                'defaults_value':'irls',
                'type': 'String',
                'range': ['irls'],
                'auto_state': 'F'
            },
            'link': {
                'defaults_value': 'logit',
                'type': 'String',
                'range': ['logit', 'probit', 'cloglog'],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }

        },
    'poisson':{
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'family': {
                'defaults_value':'gaussian',
                'type': 'String',
                'range': ['gaussian'],
                'auto_state': 'F'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'solver': {
                'defaults_value':'irls',
                'type': 'String',
                'range': ['irls'],
                'auto_state': 'F'
            },
            'link': {
                'defaults_value': 'logit',
                'type': 'String',
                'range': ['logit', 'log', 'identity', 'sqrt'],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }

        },
    'gamma':{
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'family': {
                'defaults_value':'gaussian',
                'type': 'String',
                'range': ['gaussian'],
                'auto_state': 'F'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'solver': {
                'defaults_value':'irls',
                'type': 'String',
                'range': ['irls'],
                'auto_state': 'F'
            },
            'link': {
                'defaults_value': 'inverse',
                'type': 'String',
                'range': ['inverse', 'log', 'identity'],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }

        },
        'tweedie':{
            'fitIntercept': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'family': {
                'defaults_value':'gaussian',
                'type': 'String',
                'range': ['gaussian'],
                'auto_state': 'F'
            },
            'regParam': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'solver': {
                'defaults_value':'irls',
                'type': 'String',
                'range': ['irls'],
                'auto_state': 'F'
            },
            'linkPower': {
                'defaults_value': 1,
                'type': 'Float',
                'range': [0, 1, -1, 0.5],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.0,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }

        }
}
# KMeans聚类
KMeansClusterParamtersSpace = {
            'k': {
                'defaults_value': 2,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'distanceMeasure': {
                'defaults_value': 'euclidean',
                'type': 'String',
                'range': ['euclidean', 'cosine'],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 300,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'seed': {
                'defaults_value': 1234,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.001,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# 二分KMeans聚类
BisectingKMeansClusterParamtersSpace = {
            'k': {
                'defaults_value': 2,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'distanceMeasure': {
                'defaults_value': 'euclidean',
                'type': 'String',
                'range': ['euclidean', 'cosine'],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'seed': {
                'defaults_value': 1234,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            }
        }

# 高斯混合模型聚类
GMMClusterParamtersSpace = {
            'k': {
                'defaults_value': 2,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
            'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'seed': {
                'defaults_value': 1234,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.001,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }

# Weber-Fechner聚类
WFCClusterParamtersSpace = {
            'lambda': {
                'defaults_value': 0.02,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            },
            'startScale': {
                'defaults_value': 1,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'endScale': {
                'defaults_value': 50,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'codeModel': {
                'defaults_value': 'SD',
                'type': 'String',
                'range': ['SD', 'MIN'],
                'auto_state': 'T'
            },
            'standardization': {
                'defaults_value':'1',
                'type': 'String',
                'range': ['0', '1'],
                'auto_state': 'T'
            },
            'numHashTables': {
                'defaults_value': 180,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'numBuckets': {
                'defaults_value': 10,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            }
        }

# PICCluster聚类
PICClusterParamtersSpace = {
            'k': {
                'defaults_value': 2,
                'type': 'Int',
                'range': [2, 999999],
                'auto_state': 'T'
            },
             'maxIter': {
                'defaults_value': 100,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'seed': {
                'defaults_value': 1234,
                'type': 'Int',
                'range': [1, 999999],
                'auto_state': 'T'
            },
            'tol': {
                'defaults_value': 0.001,
                'type': 'Float',
                'range': [0.0, 999999.0],
                'auto_state': 'T'
            }
        }