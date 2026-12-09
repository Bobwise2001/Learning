import numpy as np
import keras
from keras import layers
from keras import ops
#print(keras.__version__)

#----------------when to use a sequential model----------------
'''
#Define Sequential model with 3 layer
model = keras.Sequential(
    [
        layers.Dense(2, activation='relu', name='layer1'),
        layers.Dense(3, activation='relu', name='layer2'),
        layers.Dense(4, name='layer3'),
    ]
)
# Call model on a test input
x = ops.ones((3, 3))
y = model(x)

# Create 3 layers
layer1 = layers.Dense(2, activation='relu', name='layer1')
layer2 = layers.Dense(3, activation='relu', name='layer2')
layer3 = layers.Dense(4, name='layer3')

# Call layers on a test input
x = ops.ones((3, 3))
y = layer3(layer2(layer1(x)))

# Note: A sequential model is not appropriate when:
# 1) Your model has multiple inputs or multiple outputs
# 2) Any of your layers has multiple inputs or multiple outputs
# 3) You need to do layer sharing
# 4) You want non-linear topology(e.g. a residual connection,
#                                 a multi-branch model)
'''

#----------------creating a sequential model----------------
'''
model = keras.Sequential(
    [
        layers.Dense(2, activation='relu'),
        layers.Dense(3, activation='relu'),
        layers.Dense(4),
    ]
)
# A model's layers are accessible via the layers attribute:
model.layers
# You can also create a sequential model incrementally via the add() method:
model = keras.Sequential()
model.add(layers.Dense(2, activation='relu'))
model.add(layers.Dense(3, activation='relu'))
model.add(layers.Dense(4))
# There's a corresponding pop() method
# Note: a Sequential model behaves very much like a list of layers
model.pop()
print(len(model.layers)) # 2
# Sequential constructor accepts a 'name' argument
model = keras.Sequential(name='my_sequential')
model.add(layers.Dense(2, activation='relu', name='layer1'))
model.add(layers.Dense(3, activation='relu', name='layer2'))
model.add(layers.Dense(4, name='layer3'))
'''

#----------------Specifying the input shape in advance----------------
'''
# Generally, all layers in Keras need to know the input shape, in order to be
# able to create their weights. Thus, a created layer has no weights initially.
layer = layers.Dense(3)
layer.weights # Empty

# The shape of the weights depends on the shape of the inputs
# A layer creates its weights the first time it's called on an input
# Call layer on a test input:
x = ops.ones((1, 4))
y = layer(x)
layer.weights # Now it has weights, of shape(4, 3) and (3,)

# The same rule of weights applies to Sequential Models:
model = keras.Sequential(
    [
        layers.Dense(2, activation='relu'),
        layers.Dense(3, activation='relu'),
        layers.Dense(4),
    ]
)# No weights for now!!
x = ops.ones((1, 4))
y = model(x)
print("Number of weights after calling the model:", len(model.weights)) #6
model.summary()

# We can also build a Sequential model incrementally and specify the input:
model = keras.Sequential()
model.add(keras.Input(shape=(4,)))
model.add(layers.Dense(2, activation='relu'))
model.summary()
# Note: the 'Input' object is not displayed as 
# part of model.layers, because it's not a layer
'''

#----------------A common debugging workflow:add() + summary()----------------
model = keras.Sequential()
model.add(keras.Input(shape=(250,250,3))) # 250x250 RGB images
model.add(layers.Conv2D(32, 5, strides=2, activation='relu'))# filter size: 5x5x3
model.add(layers.Conv2D(32, 3, activation='relu'))# filter size: 3x3x32
model.add(layers.MaxPooling2D(3))

model.summary()

model.add(layers.Conv2D(32, 3, activation="relu"))
model.add(layers.Conv2D(32, 3, activation="relu"))
model.add(layers.MaxPooling2D(3))
model.add(layers.Conv2D(32, 3, activation="relu"))
model.add(layers.Conv2D(32, 3, activation="relu"))
model.add(layers.MaxPooling2D(2))

model.summary()
# apply global max pooling to the 4x4 feature map
model.add(layers.GlobalAveragePooling2D())
# Finally, we add a classification layer
model.add(layers.Dense(10))

