# MogSparseRegression-Example
# 2020-9-7 by linasun

from algorithmlibs.modellib.Mog.cvmogspreg import *
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split
import math
data = pd.read_csv("E:/data/pm-data.csv", header=0, sep=",")
feature = data.drop(['label'], axis=1)
print("123")
label = data.label.values
x_train, x_test, y_train, y_test = train_test_split(feature, label, test_size = 0.2)
A = x_train

m = A.shape[0]
n = A.shape[1]
b = y_train
# Setting Model Parameters
nfold = 5
nlambda = 5
k = 5  # Number of Gaussian Components
rho = 1
BETA, W, meanBIC, meanRSS, lamb = cvmogspreg(A, b).fit(nfold=5, nlambda=5, k=3,maxiter=100,tol=1e-4, rho=1)
beta_index = np.argmin(meanRSS)
b2 = BETA[:, beta_index]
predict = np.dot(A, b2)
error1 = math.sqrt(mean_squared_error(b, predict))

print("error1 ", error1)
