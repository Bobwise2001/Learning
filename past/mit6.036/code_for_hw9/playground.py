import sm
import numpy as np

'''
ac = sm.Accumulator()
print(ac.transduce([-1, 2, 3, -2, 5, 6]))

bin = sm.Binary_Addition()
print(bin.transduce([(1, 1), (1, 1), (0, 0), (0, 0)]))

test= []
print(test[:-1])

A = np.array([[1, -0.09, -0.81, 0],
              [-0.81, 0.91, 0, 0],
              [0, 0, 0.91, -0.81],
              [-0.81, 0, 0, 0.91]])
b = np.array([[0, 1, 0, 2]]).T
v = np.linalg.solve(A, b) # Av=b
print(v)
'''

def generator_pipeline(*generators):
    def typeofparams():
        print(generators)
        return 10
    def pipeline(x):
        for func in generators:
            x = func(x)
        return x
    return pipeline, typeofparams()

def add_one(x):
    return x+1
print(generator_pipeline(add_one, lambda x:2*x)[1])
