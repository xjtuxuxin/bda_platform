import numpy as np

def predict(Xtest, model):
    mu = model[1:model.shape[0]]
    label = np.dot(Xtest, mu) + model[0]
    label[label > 0.5] = 1
    label[label < 0.5] = -1
    return label
