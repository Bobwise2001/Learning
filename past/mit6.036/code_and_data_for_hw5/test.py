import code_for_hw5 as hw5
import numpy as np

x = np.array([[1]])
poly = hw5.make_polynomial_feature_fun(order=2)(x)
print(type(poly.T.tolist()[0]))