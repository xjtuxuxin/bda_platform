import numpy as np
from scipy.stats import ttest_1samp
from scipy.stats import ttest_ind

"""
/*
 * TTest         T-检验
 * @param kind   选择检验类型，1-单样本检验，2-双样本检验
 * @param mean0  总体数据的均值
 * @param alpha  检验水平，默认为0.05
 * @param Col1   双样本检验的样本一
 * @param Col2   双样本检验的样本二
 * @return       检验的p值及结论
 * @Des 单样本检验：用于小样本（样本容量小于30）的两个平均值差异程度的检验方法
 * @The null hypothesis that no significant difference between sample mean and population mean.
 * @Des 双样本检验：用于检验两个样本均值的差异程度
 * @The null hypothesis that no significant difference between the two sample means.
 * SunLina-XJTU
 * 2020-3-16
 *
 */
"""


class TTest:

    def __init__(self, data_frame, kind=1):
        self.__data_frame = data_frame
        self.__kind = kind

    def process(self, col1="", col2="", mean=0, alpha=0.05):
        data_frame = self.__data_frame  # 消除NAN
        if self.__kind == 1:
            y = ttest_1samp(data_frame, mean)
            if y[1] > alpha:
                test = "Accept null hypothesis: No significant difference between sample mean and population mean."
            else:
                test = "Reject the null Hypothesis: No significant difference between sample mean and population mean."
        elif self.__kind == 2:
            y = ttest_ind(data_frame[col1].dropna().values, data_frame[col2].dropna().values)
            if y[1] > alpha:
                test = "Accept null hypothesis: No significant difference between the two sample means."
            else:
                test = "Reject null hypothesis: No significant difference between the two sample means."
        else:
            y = [0, 0];
            test = "Please input 1 or 2, 1 meaning one-side test and 2 meaning two-sizes test"

        return y[1], test
