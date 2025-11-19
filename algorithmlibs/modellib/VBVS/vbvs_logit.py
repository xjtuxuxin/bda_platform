import numpy as np
from algorithmlibs.modellib.VBVS.logfunction import *
from algorithmlibs.modellib.VBVS.vbvs_logit_fit import *


class vbvs_logit:
    def __init__(self, X, y):
        self.__X = X
        self.__y = y

    def vbvs_logit(self, nrho=10, rhomin=-10, rhomax=10, optimal='BIC', maxiter=50, tol=1e-3):
        N = self.__X.shape[0]
        p = self.__X.shape[1]
        self.__X.insert(0, 'ones', np.ones(N))
        a0 = np.ones(p) * (1e-2)
        b0 = np.ones(p) * (1e-4)
        rho = sigmoid(np.linspace(rhomin, rhomax, nrho))
        allBIC = np.zeros(nrho)
        allVBIC = np.zeros(nrho)
        allELBO = np.zeros(nrho)
        allmodels = np.array(nrho)
        allcoef = np.zeros([p + 1, nrho])

        for i in range(0, nrho):
            print(i)
            mu, BIC, VBIC, ELBO = vbvs_logit_fit(self.__X, self.__y).fit(rho[i], a0, b0, maxiter, tol)
            allcoef[:, i] = np.transpose(mu)[0]
            allBIC[i] = BIC
            allVBIC[i] = VBIC
            allELBO[i] = (-1) * ELBO[-1]

        if optimal == 'BIC':
            loc = np.argmin(allBIC)
        elif optimal == 'VBIC':
            loc = np.argmin(allVBIC)
        elif optimal == 'ELBO':
            loc = np.argmin(allELBO)
        else:
            print("Please choose in {BIC, VBIC, ELBO}")
        mu = pd.DataFrame(allcoef[:, loc]).values

        return mu
