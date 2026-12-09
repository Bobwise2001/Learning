import numpy as np
import code_for_hw3_part2 as hw3
'''
x=np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print(x.shape)
print(np.mean(x, axis=1).shape)
print(np.transpose(np.mean(x, axis=1, keepdims=False), (1, 0)).shape)

imgs= hw3.load_mnist_single('./mnist/mnist_train0.png')
print(np.repeat(-1, 5).reshape(1,-1))
'''
th=np.array([[1], [2]])
th0=np.array([[1]])
x=np.array([[1],[2]])

print((th.T)@x+th0)