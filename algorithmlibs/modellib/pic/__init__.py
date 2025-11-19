# encoding=utf-8
import numpy as np
import matplotlib.pyplot as plt
from numpy import linalg as LA
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import rbf_kernel
from sklearn.preprocessing import normalize
from sklearn.datasets import make_blobs
import pandas as pd

def similarity(points):
    """
    亲和矩阵
    :param points:
    :return:
    """
    res = rbf_kernel(points)
    for i in range(len(res)):
        res[i, i] = 0
    return res


def spectral(points, k):
    """
    谱聚类
    :param points:
    :param k:
    :return:
    """
    W = similarity(points)
    Dn = np.diag(np.power(np.sum(W, axis=1), -0.5))
    L = np.eye(len(points)) - np.dot(np.dot(Dn, W), Dn)
    eigvals, eigvecs = LA.eig(L)
    indices = np.argsort(eigvals)[:k]
    subvecs = normalize(eigvecs[:, indices])
    return KMeans(n_clusters=k).fit_predict(subvecs)


def normvec(vec):
    """
    对一个向量进行1范数正则化
    :param vec:
    :return:
    """
    return vec / LA.norm(vec, ord=1)


def pic(points, k = 3, tol = 1e-5):
    """
    幂迭代
    :param points:
    :param k:
    :return:
    """
    n = len(points)
    W = normalize(similarity(points), norm='l1')
    v0 = np.zeros(n)
    v1 = normvec(np.random.rand(n))
    d0 = v0.copy()
    d1 = v1.copy()
    threshold = tol / n
    i = 0
    while LA.norm(d1 - d0, ord=np.inf) >= threshold:
        v0 = v1.copy()
        v1 = normvec(np.dot(W, v1))
        d0 = d1.copy()
        d1 = np.abs(v1 - v0)
        i = i+1
    print(i)
    return KMeans(n_clusters=k).fit_predict(v1.reshape(-1, 1))