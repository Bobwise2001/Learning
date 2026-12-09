import numpy as np
w_1 = np.array([[1,0,-1,0],[0,1,0,-1]])
w0_1 = np.array([[-1,-1,-1,-1]]).T
w_2 = np.array([[1,-1],[1,-1],[1,-1],[1,-1]])
w0_2 = np.array([[0],[2]])

def ReLU(z):
    return np.where(z>=0, z, 0)

def SM(z):
    return np.exp(z)/np.sum(np.exp(z))

# 3.1
x = np.array([[3],[14]])
z_1 = w_1.T@x + w0_1
a_1 = ReLU(z_1)
print('Outputs of the hidden units:',a_1)
z_2 = w_2.T@a_1 + w0_2
a_2 = SM(z_2)
print('The final output:',a_2)