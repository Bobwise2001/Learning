import numpy as np
import math
w = np.array([[1, -1, -2], [-1, 2, 1]])
x = np.array([[1], [1]])
y = np.array([[0], [1], [0]])
'''
# this implementation is too complicated :(
def softmax(z):
    exp = math.e**z
    return exp/np.sum(exp, axis=0)

def grad_nll_w(x, y, a, w):
    grad = np.zeros(w.shape)
    for k in range(w.shape[0]):
        for j in range(w.shape[1]):
            grad[k][j] = x[k][0]*(a[j][0]-y[j][0])
    return grad
'''
def SM(z):
    return np.exp(z)/np.sum(np.exp(z))

def grad_nll_w(x, y, a):
    return x@(a-y).T

z = w.T@x # shape: nx1
a = SM(z)

# 2.C
#print(grad_nll_w(x, y, a))

# 2.D
#print(a[1,0])

# 2.E
w_new = w -0.5*grad_nll_w(x, y, a)
#print(w_new)

# 2.F
a_new = SM(w_new.T@x)
print(a_new[1,0])