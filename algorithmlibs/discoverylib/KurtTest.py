import numpy as np
from scipy.stats import kurtosistest

"""
/*
 * KurtTest         检验样本是否满足正态分布
 * @param alpha     检验水平，默认为0.05
 * @return          检验的p值及结论
 * @Des 利用数据集的峰度来检验数据是否符合正态分布
 * @The null hypothesis that the sample data comes from that theoretical distribution.
 * SunLina-XJTU
 * 2020-3-16
 *
 */
"""


class KurtTest:

    def __init__(self, data_frame):
        self.__data_frame = data_frame

    def process(self, alpha=0.05):
        data_frame = self.__data_frame  # 消除NAN
        y = kurtosistest(data_frame)
        if y[1] > alpha:
            test = "Accept null hypothesis: Sample follows theoretical distribution."
        else:
            test = "Reject null hypothesis: Sample follows theoretical distribution."
        return y[1], test
