import code_for_hw8_keras as hw8
import keras
from keras.api.models import Sequential
from keras.api.layers import Dense, Conv2D, MaxPool2D, Flatten, Dropout
from keras.api.initializers import VarianceScaling

train, val = hw8.get_MNIST_data()

# 5B:
'''
layer = Dense(input_dim=28*28*1,units=10, 
              activation='softmax', use_bias=True)
layers = [layer]
hw8.run_keras_fc_mnist(train, val, layers, epochs=1, split=0.1, verbose=True, trials=5)

'''

# 5C:
'''
layers = [Dense(input_dim=28*28, units=10, activation='softmax',
                kernel_initializer=VarianceScaling(
                    scale=0.001, mode='fan_in', distribution='normal', seed=None))]
hw8.run_keras_fc_mnist(train, val, layers, 1, 0.1, True, 5)
'''

# 5D:
'''
train = train[0]/255, train[1]
val = val[0]/255, val[1]

layers = [Dense(input_dim=28*28, units=10, activation='softmax')]
val_acc_5  = hw8.run_keras_fc_mnist(train, val, layers, 5, 0.1, True, 5)
val_acc_10 = hw8.run_keras_fc_mnist(train, val, layers, 10, 0.1, True, 5)
test_acc_15 = hw8.run_keras_fc_mnist(train, val, layers, 15, 0.1, True, 5)
results = [test_acc_5, test_acc_10, test_acc_15]
print(results)
'''

# 5H:
'''
train = train[0]/255, train[1]
val = val[0]/255, val[1]

results=[]
for units in [128, 256, 512, 1024]:
    layers = [Dense(input_dim=28*28, units=units, activation='relu'),
              Dense(units=10, activation='softmax')]
    results.append(hw8.run_keras_fc_mnist(train, val, layers, 
                                          epochs=1, split=0.1, verbose=True, trials=5))
print(results)
# results: [0.9699400067329407, 0.9748399972915649, 0.9764800071716309, 0.9779800057411194]
'''

# 5I:
'''
train = train[0]/255, train[1]
val = val[0]/255, val[1]

layers = [Dense(input_dim=28*28, units=512, activation='relu'),
          Dense(units=256, activation='relu'),
          Dense(units=10, activation='softmax')]
result = hw8.run_keras_fc_mnist(train, val, layers, 
                                epochs=1, split=0.1, verbose=True, trials=5)
print(result)
# result: 0.9738399982452393
'''

# 5J:
'''
train = train[0]/255, train[1]
val = val[0]/255, val[1]

layers = [Conv2D(32, (3,3), activation='relu', padding='same', input_shape=(28,28,1)),
          MaxPool2D((2,2), padding='same'),
          Conv2D(64, (3,3), activation='relu', padding='same'),
          MaxPool2D((2,2), padding='same'),
          Flatten(),
          Dense(128, activation='relu'),
          Dropout(0.5),
          Dense(10, activation='softmax')]
result = hw8.run_keras_cnn_mnist(train, val, layers,
                                 epochs=1, split=0.1, verbose=True, trials=5)
print(result)
# result: 0.9896200060844421
'''

# 5K:
train_20, val_20 = hw8.get_MNIST_data(shift=20)
train_20 = train_20[0]/255, train_20[1]
val_20 = val_20[0]/255, val_20[1]

layers_fc = [Dense(input_dim=48*48, units=512, activation='relu'),
            Dense(units=256, activation='relu'),
            Dense(units=10, activation='softmax')]
layers_cnn = [Conv2D(32, (3,3), activation='relu', padding='same', input_shape=(48,48,1)),
            MaxPool2D((2,2), padding='same'),
            Conv2D(64, (3,3), activation='relu', padding='same'),
            MaxPool2D((2,2), padding='same'),
            Flatten(),
            Dense(128, activation='relu'),
            Dropout(0.5),
            Dense(10, activation='softmax')]

result_fc = hw8.run_keras_fc_mnist(train_20, val_20, layers_fc, 
                                   epochs=1, split=0.1, verbose=True, trials=5)
result_cnn = hw8.run_keras_cnn_mnist(train_20, val_20, layers_cnn, 
                                     epochs=1, split=0.1, verbose=True, trials=5)
print(result_fc, result_cnn)
# result_fc, result_cnn = 0.9053799867630005, 0.9696399927139282