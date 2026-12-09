import keras
import numpy as np
import code_for_hw8_keras as hw8
from keras.api.models import Sequential
from keras.api.layers import Dense, Conv1D, Flatten, MaxPooling1D
from keras.api.optimizers import Adam
from keras.api.regularizers import Regularizer
'''
imsize = 1024
prob_white = 0.1

num_filters = 1
kernel_size = 2
strides = 1
activation_conv = 'relu'

(X_train, Y_train, X_val, Y_val, X_test, Y_test) =\
                    hw8.get_image_data_1d(1000, imsize, prob_white)

layer1 = Conv1D(filters=num_filters, kernel_size=kernel_size,\
                strides=strides, use_bias=False, activation=activation_conv,\
                input_shape=(imsize,1), padding='same', kernel_regularizer=hw8.filter_reg)

activation_dense = 'linear'
num_units = 1
layer3 = Dense(units=num_units, activation=activation_dense, use_bias=False)

layers = [layer1, Flatten(), layer3]
'''

# 4B:
'''
model = Sequential()
for layer in layers:
    model.add(layer)

model.compile(loss='mse', optimizer=Adam())

model.layers[0].set_weights([np.array([1/2,1/2]).reshape(2,1,1)])
model.layers[-1].set_weights([np.ones(imsize).reshape(imsize,1)])

model.evaluate(X_test, Y_test)
'''

# 4E:
'''
data = (X_train, Y_train, X_val, Y_val, X_test, Y_test)
model,err = hw8.train_neural_counter(layers, data, 'mse')
print(err)
'''

# 4F:
'''
class filter_reg(Regularizer):
    def __init__(self, lam=1000):
        self.lam = lam
    def __call__(self, weights):
        return self.lam * keras.ops.abs(keras.ops.sum(weights))
    def get_config(self):
        return {'lam': float(self.lam)}
    
tsize = 1000
imsize = 1024
data = hw8.get_image_data_1d(tsize, imsize, 0.1)
trials = 2
results={}
for lam in [0, 1, 10, 1000]:
    err_sum=0
    for trial in range(trials):
        layer1=Conv1D(filters=1, kernel_size=2, kernel_regularizer=filter_reg(lam=lam),
                    strides=1, use_bias=False, activation='relu',
                    input_shape=(imsize,1),padding='same')
        layer3=Dense(units=1, activation='linear',use_bias=False)
        layers=[layer1,Flatten(),layer3]
        model,err = hw8.train_neural_counter(layers, data, 'mse')
        err_sum+=err
    results[str(lam)] = err_sum/trials

for k,v in results.items():
    print('Loss when lam is ',k,': ',v,sep='')
'''

# 4I:
tsize = 1000
imsize = 128
data = hw8.get_image_data_1d(tsize, imsize, 0.1)
trials= 5
err_sum=0
for trial in range(trials):
    layer1=Conv1D(filters=1, kernel_size=2, strides=1, use_bias=False, 
                activation='relu', input_shape=(imsize,1),padding='same')
    layer2=MaxPooling1D(pool_size=2, padding='same')
    layer4=Dense(units=1, activation='linear',use_bias=False)
    layers=[layer1,layer2,Flatten(),layer4]
    model, err =hw8.train_neural_counter(layers, data, 'mse', epochs=20)
    err_sum+=err
print('total average error:',err_sum/trials)