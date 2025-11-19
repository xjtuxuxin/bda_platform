import numpy as np
import pandas as pd
def vbvs_logit_xi(X,D_w):
    dot1 = np.dot(X,D_w)*X
    xi = np.sqrt(np.sum(dot1,1))
    delta_xi = np.tanh(xi/2)/(4*xi)
    delta_xi[pd.isna(delta_xi)]=1/8
    S0 = np.tile(delta_xi, (X.shape[1], 1))
    S2 = X * np.transpose(S0)
    S = np.dot(np.transpose(X),S2)
    return xi,delta_xi,S



