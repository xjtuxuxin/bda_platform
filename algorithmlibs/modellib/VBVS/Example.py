import pandas as pd
from sklearn.model_selection import train_test_split
from algorithmlibs.modellib.VBVS.vbvs_logit import *
from algorithmlibs.modellib.VBVS.predict import *

data = pd.read_csv("E:\\data\\ringnorm.csv", header=0, sep=",")
feature = data.drop(['label'], axis=1)
label = data.label.values
label[label != 1] = -1
x_train, x_test, y_train, y_test = train_test_split(feature, label, test_size=0.1)
A = x_train
m = A.shape[0]
n = A.shape[1]
x1 = vbvs_logit(x_train, y_train).vbvs_logit()
Xtest = x_test
predict_label = predict(Xtest, x1)
predict_label[predict_label > 0.5] = 1
predict_label[predict_label < 0.5] = -1
accuracy = np.sum(predict_label == pd.DataFrame(y_test)) / (y_test.shape[0])
print("acc", accuracy)


def predict(Xtest, model):
    mu = model[1:-1]
    label = np.dot(Xtest, mu) + model[0]
    return label
