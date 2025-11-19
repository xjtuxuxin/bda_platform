import numpy as np
from scipy import special
from scipy.special import gamma
import pandas as pd
import algorithmlibs.modellib.VBVS.logfunction
def vbvs_logit_VBIC(theta, p, logdetinvSigma, a, b):
    # Compute evidence lower bound
    theta[theta == 0] = np.spacing(1)
    theta[theta == 1] = 1 - np.spacing(1)
    sum1 = (-0.5)*(p*(np.log(2*np.pi)+1)-logdetinvSigma)
    s1 = special.polygamma(0,a)*(a-1)
    s2 = np.log(b)-a-np.log(gamma(a))
    s3 = np.log(theta)*theta
    s4 = np.log(1-theta)*(1-theta)
    VBIC = sum1+np.sum(pd.DataFrame(s1+s2)+s3+s4)
    return VBIC
