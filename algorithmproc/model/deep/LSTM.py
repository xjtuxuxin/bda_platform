#!/usr/bin/python3
# -*- coding: utf-8 -*-
# @File  : LSTM.py
# @Author: huan_liu
# @Date  : 2020/6/2
# @Desc  : LSTM时序数据预测

import torch
from torch import nn
from torch.autograd import Variable
from common.ConstVariables import *
from dataprocentity.ModelEntity import *
from sklearn.model_selection import train_test_split
from common.ConstVariables import *
from common.ModelParamters import *
from sklearn import metrics
from Utils.NpEncoder import *
from algorithmproc.model.model_train.ModelTrainInside import *
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# %matplotlib inline

# 定义模型
class lstm_reg(nn.Module):
    def __init__(self, input_size, hidden_size, output_size=1, num_layers=2):
        super(lstm_reg, self).__init__()

        self.rnn = nn.LSTM(input_size, hidden_size, num_layers)  # rnn
        self.reg = nn.Linear(hidden_size, output_size)  # 回归

    def forward(self, x):
        x, _ = self.rnn(x)  # (seq, batch, hidden)
        s, b, h = x.shape
        x = x.view(s * b, h)  # 转换成线性层的输入格式
        x = self.reg(x)
        x = x.view(s, b, -1)
        return x

# LSTM模型
class LSTMRequest:

    def __init__(self, parameter, ArrayEntity):

        # input_size: 2,
        # hidden_size: 4,
        # num_layers: 2,
        # output_size: 1,
        # loss_function: "MSELoss",
        # optimizer: "Adam",
        # lr: 0.01,
        # epoch: 1000

        self.__input_size = int(parameter["input_size"])
        self.__hidden_size = int(parameter["hidden_size"])
        self.__num_layers = int(parameter["num_layers"])

        self.__output_size = int(parameter["output_size"])
        self.__loss_function = parameter["loss_function"]
        self.__optimizer = parameter["optimizer"]
        self.__lr = float(parameter["lr"])
        self.__epoch = int(parameter["epoch"])

        # self.__train = parameter["train"] #根据前端所处的界面级数进行相关操作
        # if  self.__train == TRUE_STR or self.__train == TRUE_INT:
        self.__sliding_array = ArrayEntity.array
        self.__other_param = ArrayEntity.other_param

    def algorithm_process(self):
        # 定义返回结果
        output_map = {}

        #当前模型参数值
        model_current_paramters = dict()
        model_current_paramters["input_size"] = self.__input_size
        model_current_paramters["hidden_size"] = self.__hidden_size
        model_current_paramters["num_layers"] = self.__num_layers
        model_current_paramters["output_size"] = self.__output_size
        model_current_paramters["loss_function"] = self.__loss_function
        model_current_paramters["optimizer"] = self.__optimizer
        model_current_paramters["lr"] = self.__lr
        model_current_paramters["epoch"] = self.__epoch

        print("model_current_paramters:", model_current_paramters)

        # 划分Feature和Label
        if len(self.__sliding_array)!=2:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_09"
            return output_map
        #  RNN 读入的数据维度是 (seq, batch, feature)
        try:
            train_X = self.__sliding_array[0].reshape(-1, 1, self.__input_size)
            train_x = torch.from_numpy(train_X).double()
        except Exception:
            print("error:", PIPELINE_ERROR_CODE["02_00_01"])

        try:
            train_Y = self.__sliding_array[1].reshape(-1,1,self.__output_size)
            train_y = torch.from_numpy(train_Y).double()
        except Exception:
            print("error:", PIPELINE_ERROR_CODE["02_00_02"])

        # 定义网络结构
        try:
            net = lstm_reg(input_size = self.__input_size, hidden_size = self.__hidden_size, output_size = self.__output_size, num_layers=self.__num_layers)
        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
            return output_map

        #定义损失函数
        criterion = nn.MSELoss()
        if self.__loss_function == "MSELoss":
            criterion = nn.MSELoss()

        #定义优化器
        optimizer = torch.optim.Adam(net.parameters(), lr=self.__lr)

        if self.__optimizer == "Adam":
            optimizer = torch.optim.Adam(net.parameters(), lr=self.__lr)
        elif self.__optimizer == "SGD":
            optimizer = torch.optim.SGD(net.parameters(), lr=self.__lr)


        # 模型训练
        # 开始训练
        try:
            for e in range(self.__epoch):
                var_x = Variable(train_x).float()
                var_y = Variable(train_y).float()
                # 前向传播
                out = net(var_x)
                loss = criterion(out, var_y)
                # 反向传播
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
                if (e + 1) % 100 == 0:  # 每 100 次输出结果
                    print('Epoch: {}, Loss: {:.5f}'.format(e + 1, loss))

        except Exception:
            output_map[ALGORITHM_EXECUTE_RESULT] = 0
            output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_04"
            return output_map

        # # 转化为预测模式
        # net = net.eval()  # 转换成测试模式
        #
        # pred_test = net(var_x)  # 测试集的预测结果
        #
        # # 改变输出的格式
        # pred_test = pred_test.view(-1).data.numpy()
        # dataset = train_y.view(-1).data.numpy()
        #
        # # 画出实际结果和预测的结果
        # plt.plot(pred_test, 'r', label='prediction')
        # plt.plot(dataset, 'b', label='real')
        # plt.legend(loc='best')

        # # 设置模型参数
        # try:
        #     dtmodel = DecisionTreeClassifier(**model_current_paramters)
        # except Exception:
        #     output_map[ALGORITHM_EXECUTE_RESULT] = 0
        #     output_map[ALGORITHM_EXECUTE_ERROR_CODE] = "02_00_03"
        #     return output_map


        # 定义模型名称
        model_name = "LSTM"

        # 定义模型类别
        model_type = LSTM

        # 定义模型fit额外需要的参数
        fit_params = {}

        # 定义当前算法的参数空间
        model_parameters = LSTMParamtersSpace

        model_parameters_json = json.dumps(model_parameters, cls=NpEncoder)
        print("model_parameters_json:", model_parameters_json)

        # 定义模型预测函数名称，直接输出label

        model_predict_label_method = PREDICT

        # 定义模型预测函数名称，直接输出每一类label的概率
        model_predict_proba_method = PREDICT_PROBA

        # 处理成功，将结果返回

        out_model_entity = ModelEntity(model=net, model_name=model_name, model_type=model_type,
                                         model_predict_label_method=model_predict_label_method,
                                         model_predict_proba_method=model_predict_proba_method,
                                         model_fit_params=fit_params,
                                         model_paramters_space=model_parameters_json,
                                         model_current_paramters=model_current_paramters)

        output_map[ALGORITHM_EXECUTE_RESULT] = 1

        # o1 定义训练好的模型和类别
        output_port_01 = out_model_entity
        output_map[OUTPUT_PORT_PREFIX + "01"] = output_port_01
        return output_map

