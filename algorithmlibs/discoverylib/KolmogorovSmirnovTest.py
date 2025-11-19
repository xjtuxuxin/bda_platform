import numpy as np
from scipy.stats import kstest

"""
/*
 * KolmogorovSmirnovTest  检验样本是否符合理想分布
 * @param distName 理想分布的名称
 * @param mean     理想分布的均值
 * @param variance 理想分布的方程
 * @return  检验的p值和检验结果
 * @Des 基于累积分布函数，用以检验与另一理想分布是否相同
 * @The null hypothesis that the sample data comes from that theoretical distribution.
 * SunLina-XJTU
 * 2020-3-16
 *
 */
"""


class KolmogorovSmirnovTest:

    def __init__(self, data_frame):
        self.__data_frame = data_frame

    def process(self, mean, variance, dist_name='norm', alpha=0.05):
        data_frame = self.__data_frame  # 消除NAN
        y = kstest(data_frame, dist_name, (mean, variance))
        if y[1] > alpha:
            test = "Accept null hypothesis: Sample follows theoretical distribution."
        else:
            test = "Reject null hypothesis: Sample follows theoretical distribution."
        return y[1], test
