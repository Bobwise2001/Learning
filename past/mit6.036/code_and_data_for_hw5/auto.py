import numpy as np
import code_for_hw5 as hw5

#-------------------------------------------------------------------------------
# Auto Data
#-------------------------------------------------------------------------------

# Returns a list of dictionaries.  Keys are the column names, including mpg.
auto_data_all = hw5.load_auto_data('auto-mpg-regression.tsv')

# The choice of feature processing for each feature, mpg is always raw and
# does not need to be specified.  Other choices are hw5.standard and hw5.one_hot.
# 'name' is not numeric and would need a different encoding.
features1 = [('cylinders', hw5.standard),
            ('displacement', hw5.standard),
            ('horsepower', hw5.standard),
            ('weight', hw5.standard),
            ('acceleration', hw5.standard),
            ('origin', hw5.one_hot)]

features2 = [('cylinders', hw5.one_hot),
            ('displacement', hw5.standard),
            ('horsepower', hw5.standard),
            ('weight', hw5.standard),
            ('acceleration', hw5.standard),
            ('origin', hw5.one_hot)]

# Construct the standard data and label arrays
#auto_data[0] has the features for choice features1
#auto_data[1] has the features for choice features2
#The labels for both are the same, and are in auto_values
auto_data = [0, 0]
auto_values = 0
auto_data[0], auto_values = hw5.auto_data_and_values(auto_data_all, features1)
auto_data[1], _ = hw5.auto_data_and_values(auto_data_all, features2)

#standardize the y-values
auto_values, mu, sigma = hw5.std_y(auto_values)
print("mu={}, sigma={}".format(mu, sigma))

#-------------------------------------------------------------------------------
# Analyze auto data
#-------------------------------------------------------------------------------
# 9C-D:
'''
lams_1=[]; results_1=np.zeros((2, 2, 11))
for i in range(11):
    lams_1.append(0.01*i)
poly_data=[0, 0]
for order in range(1, 3):
    poly_data[0], poly_data[1] = (hw5.make_polynomial_feature_fun(order)(auto_data[0]), 
                                  hw5.make_polynomial_feature_fun(order)(auto_data[1]))
    print("order={}:".format(order), poly_data[0].shape, poly_data[1].shape)
    for l in range(11):
        for f_num in range(2):
            rmse = hw5.xval_learning_alg(poly_data[f_num], auto_values, lams_1[l], k=10)
            results_1[f_num,order-1,l]=rmse*sigma
min_index1, minimum1 = (np.unravel_index(np.argmin(results_1), results_1.shape), np.min(results_1))
print("reaches minimum={}, using (feature set#,order,lam)=({},{},{})".format(minimum1, min_index1[0]+1, min_index1[1]+1, lams_1[min_index1[2]]))

lams_2=[]; results_2=np.zeros((2, 1, 11))
for i in range(11):
    lams_2.append(20*i)
order = 3
poly_data[0], poly_data[1] = (hw5.make_polynomial_feature_fun(order)(auto_data[0]), 
                                  hw5.make_polynomial_feature_fun(order)(auto_data[1]))
print("order={}:".format(order), poly_data[0].shape, poly_data[1].shape)
for l in range(11):
    for f_num in range(2):
        rmse = hw5.xval_learning_alg(poly_data[f_num], auto_values, lams_2[l], k=10)
        results_2[f_num, 0, l]=rmse*sigma
min_index2, minimum2 = (np.unravel_index(np.argmin(results_2), results_2.shape), np.min(results_2))
print("reaches minimum={}, using (feature set#,order,lam)=({},{},{})".format(minimum2, min_index2[0]+1, min_index2[1]+1, lams_2[min_index2[2]]))
'''
# 9E:
lams=[]; results = []
for i in range(11):
    lams.append(20*i)
order = 3
poly_data = hw5.make_polynomial_feature_fun(order)(auto_data[0])
for lam in lams:
    results.append(sigma*hw5.xval_learning_alg(poly_data, auto_values, lam, 10))
    min_index, minimum = (results.index(min(results)), min(results))
print("[lambda, RMSE_value]=[{}, {}]".format(lams[min_index], minimum))
#Your code for cross-validation goes here
#Make sure to scale the RMSE values returned by xval_learning_alg by sigma,
#as mentioned in the lab, in order to get accurate RMSE values on the dataset

