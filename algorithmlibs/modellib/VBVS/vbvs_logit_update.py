import numpy as np
import pandas as pd
from algorithmlibs.modellib.VBVS.logfunction import *
def vbvs_logit_update(theta,S,E_a,t_mu,b0,a,lam,p):
    theta = pd.DataFrame(theta)
    Omega1 = np.dot(theta,np.transpose(theta))
    Omega2 = np.diag(theta*(1-theta))
    Omega = Omega1 + Omega2
    invSigma = pd.DataFrame(np.diag(E_a)+2*S*(Omega))
    Sigma = np.linalg.pinv(invSigma)
    tt = 0.5*pd.DataFrame(t_mu) * theta
    mu = np.dot(pd.DataFrame(Sigma),tt)
    D_w = np.dot(mu,np.transpose(mu))+Sigma
    b = b0 + 0.5*np.diagonal(D_w)
    E_a = a/b
    tempt1 = mu * np.transpose(t_mu.reshape((1,-1))) /2
    tempt2 = np.diagonal(S)*np.diagonal(D_w)
    tempt3 = np.zeros(p)
    for k in range(0,p):
        tempt3[k] = np.sum(pd.DataFrame(S[k])*theta*pd.DataFrame(D_w[k]))
    tempt3 = pd.DataFrame(tempt3)-pd.DataFrame(tempt2)*theta
    tmp = pd.DataFrame(lam*np.ones(tempt3.shape[0])) + pd.DataFrame(tempt1) - pd.DataFrame(tempt2) -2*tempt3
    theta = sigmoid(tmp)
    theta[0][0]=1
    return theta, Omega, invSigma, mu, Sigma, D_w, b, E_a








