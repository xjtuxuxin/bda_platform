import numpy as np
import pandas as pd
from algorithmlibs.modellib.VBVS.logfunction import *
def vbvs_logit_ELBO(mu, invSigma, theta, rho, xi, delta_xi, a, b0, b, logdetinvSigma):
    # Compute evidence lower bound
    theta[theta == 0] = np.spacing(1)
    theta[theta == 1] = 1 - np.spacing(1)

    mu = pd.DataFrame(mu)
    s11 = np.dot(np.transpose(mu), invSigma)
    s1 = np.dot(s11, mu) # s1=u'*invSigma*mu
    s2 = np.sum(xi)
    # s2 = logdet.logdet(invSigma)
    s3 = np.log(rho / theta) * theta
    s4 = np.log((1 - rho) / (1 - theta)) * (1 - theta)
    sum1 = 0.5 * (s1 - logdetinvSigma - s2)
    sum2 = np.sum(s3 + s4)
    s5 = np.sum(a * ((b0 / b) + np.log(b)))
    s6 = delta_xi * xi*xi
    s7 = logsigmoid(xi)
    ELBO = sum1 + sum2[0] - s5 + np.sum(s6 + s7)
    return ELBO,logdetinvSigma

