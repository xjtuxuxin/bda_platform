# -*- coding: utf-8 -*-
# @File  : SPLBoost.PY
# @Author: huan_liu
# @Date  : 2020/8/10  9:56
# @Desc  : 第一版SPLBoost

import numpy as np
from sklearn.tree import DecisionTreeClassifier

class SPLBoost:
    def __init__(self, lamb = 4 ,iteration = 100,inneriteration =1,max_depth=None,
                 min_samples_split=2, min_samples_leaf=1, min_weight_fraction_leaf=0.0,
                 min_impurity_decrease=0.0, min_impurity_split=None, init=None, random_state=None,
                 max_features=None, verbose=0, max_leaf_nodes=None):
        # self.datafeatures = datafeatures                                # 特征矩阵
        # self.dataclass = dataclass                                      # 标签矩阵
        self.lamb = lamb                                                # 自步算法中的λ
        self.iteration = iteration                                      # SPLBoost中的迭代次数
        self.inneriteration = inneriteration                            # SPLBoost中每一个弱分类器迭代的次数
        self.max_depth = max_depth                                      # 每个弱分类器的最大树深度
        self.alpha_all = np.zeros((1,self.iteration))
        self.V_num=np.zeros((1,self.iteration))
        self.testerror_spl = []
        self.loss_itt = []
        self.model = {}
        self.trainerror_spl = {}
        self.classes_ = None

        # self.D = np.ones((len(self.dataclass),1))/len(self.dataclass)   # 初始化样本权重为1/n
        # self.estimateclasssum = np.zeros(self.dataclass.shape)          #% This variable will contain the results of the single weak % classifiers weight by their alpha
        # self.estimateclasstotal = np.ones(self.dataclass.shape)         # -1,+1
        # self.boundary = list(np.amin(self.datafeatures,axis = 0))+list(np.amax(self.datafeatures,axis = 0)) # Calculate max min of the data
        # self.v = np.ones((len(self.dataclass),1))
        # self.loss_t = np.ones((len(self.dataclass),1))

        self.D = None   # 初始化样本权重为1/n
        self.estimateclasssum = None          #% This variable will contain the results of the single weak % classifiers weight by their alpha
        self.estimateclasstotal = None         # -1,+1
        self.boundary = None # Calculate max min of the data
        self.v = None
        self.loss_t = None
        self.source_trans_label_map = {}
        self.trans_source_label_map = {-1:-1,1:1}

    def fit(self,X,y):

        # 将输入的DataFrame数据处理成array数据
        X = np.array(X)
        y = np.array(y)
        if len(y.shape) == 2:
            y = y.reshape(len(y))
        source_label = np.unique(y)

        if len(source_label)!=2:
            print("待分类不为2")
        else:
            self.classes_ = source_label
            if -1 in source_label and 1 in source_label:
                print("原始label不需要转化")
            else:
                self.source_trans_label_map[source_label[0]]=-1
                self.trans_source_label_map[-1] = source_label[0]
                self.source_trans_label_map[source_label[1]] = 1
                self.trans_source_label_map[1] = source_label[1]
                print("创建标签转化Map成功")
        #转化y
        y[y==source_label[0]] = -1
        y[y==source_label[1]] = 1

        self.D = np.ones(y.shape)/len(y)   # 初始化样本权重为1/n
        self.estimateclasssum = np.zeros(y.shape)          #% This variable will contain the results of the single weak % classifiers weight by their alpha
        self.estimateclasstotal = np.ones(y.shape)         # -1,+1
        self.boundary = list(np.amin(X,axis = 0))+list(np.amax(X,axis = 0)) # Calculate max min of the data
        self.v = np.ones(y.shape)
        self.loss_t = np.ones(y.shape)

        for t in range(0,self.iteration):
            Lambda = self.lamb

            if t<3:
                Lambda = 1e100

            for i in range(0,self.inneriteration):
                #更新分类器
                treetrained = DecisionTreeClassifier(max_depth=self.max_depth)
                # 当前样本权重
                sample_weight = (self.v * self.D) / np.sum(self.v * self.D)
                treetrained.fit(X, y, sample_weight=sample_weight)
                estimateclass = treetrained.predict(X).reshape(y.shape)
                # estimateproba = treetrained.predict_proba(X)

                #当前分错的样本，1为分错，0为分对
                estimatelasserr = np.transpose((estimateclass!=y)+0)
                # err = np.sum(estimatelasserr*sample_weight)

                err = np.dot(estimatelasserr,sample_weight)
                # 防止alpha过大
                err =np.amax(max(err,0.01)) #这里加个np.max是为了提取[[0.2]]为0.2

                alpha = min(1, 1 / 2 * np.log((1 - err) / err))

                # % Store the model parameters
                self.model[t] = {}
                self.model[t]['alpha'] = alpha
                self.model[t]['treetrained'] = treetrained
                self.model[t]['boundary'] = self.boundary

                # 更新V
                loss = self.loss_t*np.exp(-1*(self.model[t]['alpha']*y*estimateclass))

                self.v = ((loss<Lambda)+0)*(1-loss/Lambda) #linear
                # self.v = ((loss < Lambda) + 0)  # hard
                # self.v = np.power(((loss < Lambda) + 0) * (1 - loss / Lambda),(10/3))  # lowerconvex
                # self.v = np.power(((loss < Lambda) + 0) * (1 - loss / Lambda),(1/3))  # upperconvex

            # 内层循环结束
            self.alpha_all[0,t] = alpha
            self.V_num[0,t] = sum(loss>alpha)
            self.loss_itt.append(loss)

            #% 更新样本权重
            self.D = self.D* np.exp(-1*self.model[t]['alpha']*y*estimateclass)
            self.D = self.D/sum(self.D)
            self.loss_t = self.loss_t*np.exp(-1*self.model[t]['alpha']*y*estimateclass)

            self.estimateclasssum = self.estimateclasssum + np.dot(estimateclass,self.model[t]['alpha'])
            self.estimateclasstotal = np.sign(self.estimateclasssum)

            self.model[t]['error'] = sum(self.estimateclasstotal!=y)/len(y)

            self.trainerror_spl[t] = self.model[t]['error']

            # print("第 {} 次迭代的error为: {}".format(t+1,self.trainerror_spl[t]))

        # 结束外层循环

        print("训练完成")

    def predict(self, X):


        # 将输入的DataFrame数据处理成array数据
        X = np.array(X)
        estimateclasssum_2 = np.zeros(len(X))
        # estimateclasstotal_2 = np.zeros(len(X))

        for t in range(0,len(self.model)):

            estimateclasssum_2 = estimateclasssum_2 + self.model[t]['alpha'] * self.model[t]['treetrained'].predict(X)

        estimateclasstotal_2 = np.sign(estimateclasssum_2)

        # 转换符号输出
        estimateclasstotal_2[estimateclasstotal_2== -1] = self.trans_source_label_map[-1]

        estimateclasstotal_2[estimateclasstotal_2 == 1] = self.trans_source_label_map[1]
        return estimateclasstotal_2


    def predict_proba(self,X):

        # 将输入的DataFrame数据处理成array数据
        X = np.array(X)
        estimateproba = np.zeros((len(X),2))
        alpha_sum = 0

        for t in range(0,len(self.model)):
            estimateproba = estimateproba + self.model[t]['alpha'] * self.model[t]['treetrained'].predict_proba(X)
            alpha_sum = alpha_sum + self.model[t]['alpha']

        estimateproba = estimateproba/alpha_sum

        return estimateproba
