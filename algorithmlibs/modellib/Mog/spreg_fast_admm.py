import numpy as np
import pandas as pd
from algorithmlibs.modellib.Mog.stepfunction import *
from numpy.linalg import pinv
import math


def spreg_fast_admm(A, b, lamb, rho):
    MAX_ITER = 50
    ABSTOL = 1e-4
    RELTOL = 1e-2
    eta = 0.999
    # Data Preprocessing
    [m, n] = A.shape
    Atb = np.dot(np.transpose(A), b)
    ## ADMM Solver
    z_old = np.zeros(n)
    u_old = np.zeros(n)
    zhat = z_old
    uhat = u_old
    alpha = 1
    alpha_old = 0
    c_old = 0
    objval = np.zeros(MAX_ITER)
    r_norm = np.zeros(MAX_ITER)
    s_norm = np.zeros(MAX_ITER)
    eps_pri = np.zeros(MAX_ITER)
    eps_dual = np.zeros(MAX_ITER)

    # Cache the Factorization
    L, U = factor(A, rho)
    for i in range(0, MAX_ITER):
        q = Atb + rho * (zhat - uhat)
        if m >= n:
            Lq = np.dot(pinv(L), q)
            x = np.dot(pinv(U), Lq)
        else:
            Aq = np.dot(A, q)
            LAq = np.dot(pinv(L), Aq)
            ULq = np.dot(pinv(U), LAq)
            AULq = np.dot(np.transpose(A), ULq)
            x = q / rho - AULq / (rho ** 2)
        # z-updata
        z = shrinkage(x + uhat, lamb / rho)
        # u-updata
        xz = x - z
        u = uhat + xz
        # c-updata
        zz = z - zhat
        c = rho * (np.dot(xz, xz) + np.dot(zz, zz))
        if c < eta * c_old:
            alpha_new = 1 + math.sqrt(1 + 4 * alpha ** 2)
            alpha_factor = alpha_old / alpha_new
            zhat_new = z + (z - z_old) * alpha_factor
            uhat_new = u + (u - u_old) * alpha_factor
        else:
            alpha_new = 1
            zhat_new = z_old
            uhat_new = u_old
            c = c_old / eta
        # New Parameter Update
        z_old = z
        u_old = u
        c_old = c
        alpha_old = alpha
        alpha = alpha_new
        zhat = zhat_new
        uhat = uhat_new

        # diagnostics,reporting,termination checks
        objval[i] = objective(A, b, lamb, x, z)
        r_norm[i] = np.linalg.norm(x - z)
        s_norm[i] = np.linalg.norm((z - z) * (-1 * rho))
        eps_pri[i] = np.sqrt(n) * ABSTOL + RELTOL * max(np.linalg.norm(x, 2), np.linalg.norm(-1 * z, 2))
        eps_dual[i] = np.sqrt(n) * ABSTOL + RELTOL * np.linalg.norm(rho * u, 2)
        if r_norm[i] < eps_pri[i] and s_norm[i] < eps_dual[i]:
            break

    return z
