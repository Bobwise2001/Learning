import code_for_hw8_keras as hw8
import warnings
import numpy as np
np.random.seed(0)
warnings.filterwarnings('ignore')
data_nums = ['1', '2', '3', '4']
'''
f1 = open('./2D_results/val_accs.txt','a'); f2 = open('./2D_results/test_accs.txt', 'a')
for data_index in range(4):
    data_name = data_nums[data_index]
    _, _, classes = hw8.get_data_set(hw8.dataset_paths(data_name)[0])
    archs_list = hw8.archs(classes)
    for arch in archs_list:
        print('******************************************************************')
        print('data_name:',data_name,'arch number:',archs_list.index(arch), sep='')
        val_acc, test_acc = hw8.run_keras_2d(data_name, arch, epochs=10, display = False, trials=5)
        f1.write(str(val_acc)+'\t'); f2.write(str(test_acc)+'\t')
    f1.write('\n'); f2.write('\n')
f1.close(); f2.close()
'''

'''
_, _, classes = hw8.get_data_set(hw8.dataset_paths('3')[0])
archs_list = hw8.archs(classes)
val_acc, test_acc = hw8.run_keras_2d('3', archs_list[0], epochs=10, display=False, trials=5, verbose=False)
print(val_acc)
'''

# 3C:
'''
_, _, classes = hw8.get_data_set(hw8.dataset_paths('3')[0])
arch = [hw8.Dense(input_dim=2, units=200, activation='relu'),
        hw8.Dense(units=200, activation='relu'),
        hw8.Dense(units=classes, activation="softmax")]
val_acc, test_acc = hw8.run_keras_2d('3', arch, epochs=100, display=True, trials=1, verbose=True)
'''

# 3C:
'''
results_4c=[]
_, _, classes = hw8.get_data_set(hw8.dataset_paths('3class')[0])
archs_list = hw8.archs(classes)
for arch in archs_list:
    rs, _ = hw8.run_keras_2d('3class', arch, epochs=10, trials=5,
                             split=0.5, display=False, verbose=False)
    results_4c.append(rs)
print(results_4c)
'''

# 3G:
'''
def softmax(Z):
    return np.exp(Z)/np.sum(np.exp(Z), axis=0, keepdims=False)

_, _, classes = hw8.get_data_set(hw8.dataset_paths('3class')[0])
arch=[hw8.Dense(units=classes, activation='softmax')]
rs, _ = hw8.run_keras_2d('3class', arch, epochs=10, trials=1,
                        split=0.5, display=False, verbose=False)
W, W0 = arch[0].get_weights()
W0 = W0.reshape(W0.shape[0],1)
X = np.array([[-1,0], [1,0], [0,-11], [0,1], 
              [-1,-1], [-1,1], [1,1], [1,-1]]).T
A = softmax(W.T@X + W0)
ypred = np.argmax(A, axis=0, keepdims=True)
print(ypred)
'''
