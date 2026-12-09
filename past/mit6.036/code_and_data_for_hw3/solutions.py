import hw2
import numpy as np

#1C and 1H
'''
labels = np.array([[-1, -1, 1, 1]])
data = np.array([[200, 800, 200, 800], [.2, .2, .8, .8], [1, 1, 1, 1]])
data_new = np.array([[.2, .8, .2, .8], [.2, .2, .8, .8], [1, 1, 1, 1]])

def perceptron_through_origin(data, labels, params={}, hook=None):
    T=params.get('T', 4500000)
    d, n = data.shape
    th = np.zeros((d, 1))
    mistake_n = 0
    for t in range(T):
        for i in range(n):
            x = data[:, i:i+1]
            y = labels[:, i:i+1]
            if y*(np.dot(th.T, x)) <= 0:
                mistake_n +=1
                th += x*y
    return (th, mistake_n)
mistake_n = perceptron_through_origin(data, labels)[1]
mistake_n_new = perceptron_through_origin(data_new, labels)[1]
print("#mistakes on the original data set:{}".format(mistake_n))
print("#mistakes on the new data set:{}".format(mistake_n_new))
'''

#2A
'''
data = np.array([[2, 3, 4, 5]])
labels = np.array([[1, 1, -1, -1]])
th, th0=hw2.perceptron(data, labels)
print(th, th0)
'''

#2E
'''
data = np.array([[0, 0, 0, 0], [1, 0, 0, 0], 
                 [0, 1, 0, 0], [0, 0, 1, 0], 
                 [0, 0, 0, 1], [0, 0, 0, 0]])
labels=np.array([[1, 1, -1, -1]])
th, th0 = hw2.perceptron(data, labels)
print(th, th0)
'''

#2G
data = np.array([[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0],
                 [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0],
                 [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]])
labels = np.array([[1, 1, -1, -1, 1, 1]])

th, th0 = hw2.perceptron(data, labels)
print(th, th0)