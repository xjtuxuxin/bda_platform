import numpy as np
from scipy.stats import chisquare

"""
/*
 * ChiSquareTest    卡方检验
 * @param alpha     检验水平，默认为0.05
 * @param featuresCol 卡方检验的特征
 * @param labelCol  卡方检验的标签
 * @return          检验的p值及结论
 * @Des 基于数据的标签对特征进行pearson卡方检验
 * @The null hypothesis is that the occurrence of the outcomes is statistically independent.
 * SunLina-XJTU
 * 2020-3-16
 *
 */
"""


class ChiSquareTest:

    def __init__(self, data_frame):
        self.__data_frame = data_frame

    def process(self, feature_col, label_col, alpha=0.05):
        data_frame = self.__data_frame  # 消除NAN
        y = chisquare(data_frame[feature_col], data_frame[label_col])
        if y[1] > alpha:
            test = "Accept null hypothesis: the occurrence of the outcomes is statistically independent."
        else:
            test = "Reject null hypothesis: the occurrence of the outcomes is statistically independent."
        return y[1], test
