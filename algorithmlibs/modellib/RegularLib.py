#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : RegularLib.py
# @Author: linasun
# @Date  : 2019/7/30
# @Desc  : 线性回归模型的正则化算子：L1、L2、L1/2
import numpy as np
import math


class RegularRequest:
    def __init__(self, x, t):
        self.__x = x
        self.__t = t

    def soft(self):
        absT = np.abs(self.__t)
        if np.sum(absT) == 0:
            y = self.__x
        else:
            y1 = RegularRequest(np.abs(self.__x) - self.__t, 0).max_vector()

            y = np.multiply(np.sign(self.__x), y1)

        return y

    # def half(self):
    #     n = self.__x.size
    #     xt = np.zeros((n, 1))
    #     for idx in range(0, n):
    #         lamt = np.power(54, 1 / 3) / 4 * np.power(self.__t, 2 / 3)
    #         ind = np.abs(self.__x[idx])
    #         if ind > lamt:
    #
    #             ac = np.power((np.abs(self.__x[idx]) / 3), -1.5)
    #             acv = self.__t / 8 * ac
    #             phi = math.acos(acv)
    #             xt[idx] = 2 / 3 * self.__x[idx] * (1 + math.cos(2 / 3 * (math.pi - phi)))
    #         else:
    #             xt[idx] = 0
    #     return xt
    def half(self):
        n = self.__x.size
        xt = np.zeros(n)
        for idx in range(0, n):
            lamt = np.power(54, 1 / 3) / 4 * np.power(self.__t, 2 / 3)
            ind = np.abs(self.__x[idx])
            if ind > lamt:

                ac = np.power((np.abs(self.__x[idx]) / 3), -1.5)
                acv = self.__t / 8 * ac
                phi = math.acos(acv)
                xt[idx] = 2 / 3 * self.__x[idx] * (1 + math.cos(2 / 3 * (math.pi - phi)))
            else:
                xt[idx] = 0
        return xt

    def two(self):
        n = self.__x.size
        xt = np.zeros((n, 1))
        for idx in range(0, n):
            xt[idx] = self.__x[idx] / (1 + self.__t)
        return xt

    def max_value(self):
        if self.__x > self.__t:
            m = self.__x
        else:
            m = self.__t
        return m

    def max_vector(self):
        n = self.__x.size
        m = np.zeros(n)
        for idx in range(0, n):
            if self.__x[idx] > self.__t:
                m[idx] = self.__x[idx]
            else:
                m[idx] = self.__t
        return m
