import math
import numpy as np
import pandas as pd
from algorithmlibs.modellib.VBVS.vbvs_logit_update import *
from algorithmlibs.modellib.VBVS.vbvs_logit_ELBO_ini import *
from algorithmlibs.modellib.VBVS.vbvs_logit_xi import *
# import logdet
from algorithmlibs.modellib.VBVS.logfunction import *
from algorithmlibs.modellib.VBVS.vbvs_logit_ELBO import *
from scipy.special import gamma
from algorithmlibs.modellib.VBVS.vbvs_logit_VBIC import *
class vbvs_logit_fit:
    def __init__(self,X,y):
        self.__X = X
        self.__y = y

    def fit(self,rho, a0, b0, maxiter, tol):
        N = self.__X.shape[0]
        p = self.__X.shape[1]-1
        # self.__X.insert(0, 'ones', np.ones(N))
        p = p+1
        lam = math.log(rho/(1-rho))
        theta = np.ones(p)
        a0 = np.append(1e-2,a0)
        b0 = np.append(1e-4,b0)
        a = a0 + 0.5
        t_mu = np.dot(np.transpose(self.__X), self.__y)
        delta_xi = np.ones(N)/8
        E_a = a0 / b0
        # S = np.dot(np.transpose(self.__X), np.dot(self.__X,delta_xi))
        S0 = np.tile(delta_xi,(self.__X.shape[1],1))
        S2 = self.__X*np.transpose(S0)
        S = np.dot(np.transpose(self.__X), S2)
        theta, Omega, invSigma, mu, Sigma, D_w, b, E_a = vbvs_logit_update(theta, S, E_a, t_mu, b0, a, lam, p)
        ELBO_last = vbvs_logit_ELBO_ini(mu, invSigma, theta, rho, a, b0, b, N)[0]
        MU = mu
        ELBO = np.zeros(maxiter)
        converge = False
        t=0
        while not converge:
            xi,delta_xi,S = vbvs_logit_xi(self.__X,D_w)
            theta, Omega, invSigma, mu, Sigma, D_w, b, E_a = vbvs_logit_update(theta, S, E_a, t_mu, b0, a, lam, p)
            logdetinvSigma = logdet(invSigma)
            ELBOValue = vbvs_logit_ELBO(mu, invSigma, theta, rho, xi, delta_xi, a, b0, b, logdetinvSigma)
            ELBO[t]=ELBOValue[0]
            t += 1
            print("iter ",t)
            # MU=[MU,mu]
            if t>= maxiter :
                converge = True
            elif np.abs(ELBO_last - ELBO[t])<tol:
                converge = True

        ELBO = ELBO[0:t-1]
        s1 = (1+ np.log(b0))*a0
        s2 = np.log(gamma(a))-np.log(gamma(a0))+0.5
        ELBO = ELBO + np.sum(s1+s2)
        VBIC = vbvs_logit_VBIC(theta,p,logdetinvSigma,a,b)
        gamma0 = theta
        gamma0[gamma0 < 0.5] = 0
        gamma0[gamma0 > 0.5] = 1
        p1 = np.sum(gamma0 !=0)
        coef = np.zeros(gamma0.shape)
        coef=mu
        sum1 =2*np.sum(np.log(1+np.exp(np.dot(self.__X,coef)*((-1)*self.__y))))
        sum2 = p1*np.log(N)
        X = self.__X
        y = self.__y
        exp1=1+np.exp(np.dot(self.__X,coef)*((-1)*pd.DataFrame(self.__y)))
        BIC = 2*np.sum(np.log(exp1))+p1*np.log(N)
        return mu,BIC,VBIC,ELBO


















