import pdb
import numpy as np
import code_for_hw3_part2 as hw3

#-------------------------------------------------------------------------------
# Auto Data
#-------------------------------------------------------------------------------

# Returns a list of dictionaries.  Keys are the column names, including mpg.
auto_data_all = hw3.load_auto_data('auto-mpg.tsv')

# The choice of feature processing for each feature, mpg is always raw and
# does not need to be specified.  Other choices are hw3.standard and hw3.one_hot.
# 'name' is not numeric and would need a different encoding.
features = [('cylinders', hw3.raw),
            ('displacement', hw3.raw),
            ('horsepower', hw3.raw),
            ('weight', hw3.raw),
            ('acceleration', hw3.raw),
            ## Drop model_year by default
            ## ('model_year', hw3.raw),
            ('origin', hw3.raw)]

# Construct the standard data and label arrays
auto_data, auto_labels = hw3.auto_data_and_labels(auto_data_all, features)
print('auto data and labels shape', auto_data.shape, auto_labels.shape)

if False:                               # set to True to see histograms
    import matplotlib.pyplot as plt
    for feat in range(auto_data.shape[0]):
        print('Feature', feat, features[feat][0])
        # Plot histograms in one window, different colors
        plt.hist(auto_data[feat,auto_labels[0,:] > 0])
        plt.hist(auto_data[feat,auto_labels[0,:] < 0])
        plt.show()
        # Plot histograms in two windows, different colors
        fig,(a1,a2) = plt.subplots(nrows=2)
        a1.hist(auto_data[feat,auto_labels[0,:] > 0])
        a2.hist(auto_data[feat,auto_labels[0,:] < 0])
        plt.show()

print("-------------------------------auto data analysis---------------------------------")
#-------------------------------------------------------------------------------
# Analyze auto data
#-------------------------------------------------------------------------------
# Your code here to process the auto data
'''
features_1 = [('cylinders', hw3.raw),
              ('displacement', hw3.raw),
              ('horsepower', hw3.raw),
              ('weight', hw3.raw),
              ('acceleration', hw3.raw),
              ('origin', hw3.raw)]

features_2 = [('cylinders', hw3.one_hot),
              ('displacement', hw3.standard),
              ('horsepower', hw3.standard),
              ('weight', hw3.standard),
              ('acceleration', hw3.standard),
              ('origin', hw3.one_hot)]

auto_data_1, auto_labels = hw3.auto_data_and_labels(auto_data_all, features_1)
auto_data_2, auto_labels = hw3.auto_data_and_labels(auto_data_all, features_2)

# accuracies(perceptron, averaged perceptron) for T=1, feature set 1:
ac_per_t1f1, ac_ave_t1f1 = (hw3.xval_learning_alg(hw3.perceptron, auto_data_1, auto_labels, 10, 1),\
                            hw3.xval_learning_alg(hw3.averaged_perceptron, auto_data_1, auto_labels, 10, 1))
print("ac_per_t1f1:{}\nac_ave_t1f1:{}".format(ac_per_t1f1, ac_ave_t1f1))
# accuracies(perceptron, averaged perceptron) for T=1, feature set 2:
ac_per_t1f2, ac_ave_t1f2 = (hw3.xval_learning_alg(hw3.perceptron, auto_data_2, auto_labels, 10, 1),\
                            hw3.xval_learning_alg(hw3.averaged_perceptron, auto_data_2, auto_labels, 10, 1))
print("ac_per_t1f2:{}\nac_ave_t1f2:{}".format(ac_per_t1f2, ac_ave_t1f2))

# accuracies(perceptron, averaged perceptron) for T=10, feature set 1:
ac_per_t10f1, ac_ave_t10f1 = (hw3.xval_learning_alg(hw3.perceptron, auto_data_1, auto_labels, 10, 10),\
                            hw3.xval_learning_alg(hw3.averaged_perceptron, auto_data_1, auto_labels, 10, 10))
print("ac_per_t1f1:{}\nac_ave_t1f1:{}".format(ac_per_t10f1, ac_ave_t10f1))
# accuracies(perceptron, averaged perceptron) for T=10, feature set 2:
ac_per_t10f2, ac_ave_t10f2 = (hw3.xval_learning_alg(hw3.perceptron, auto_data_2, auto_labels, 10, 10),\
                            hw3.xval_learning_alg(hw3.averaged_perceptron, auto_data_2, auto_labels, 10, 10))
print("ac_per_t1f2:{}\nac_ave_t1f2:{}".format(ac_per_t10f2, ac_ave_t10f2))

# accuracies(perceptron, averaged perceptron) for T=50, feature set 1:
ac_per_t50f1, ac_ave_t50f1 = (hw3.xval_learning_alg(hw3.perceptron, auto_data_1, auto_labels, 10, 50),\
                            hw3.xval_learning_alg(hw3.averaged_perceptron, auto_data_1, auto_labels, 10, 50))
print("ac_per_t1f1:{}\nac_ave_t1f1:{}".format(ac_per_t50f1, ac_ave_t50f1))
# accuracies(perceptron, averaged perceptron) for T=50, feature set 2:
ac_per_t50f2, ac_ave_t50f2 = (hw3.xval_learning_alg(hw3.perceptron, auto_data_2, auto_labels, 10, 50),\
                            hw3.xval_learning_alg(hw3.averaged_perceptron, auto_data_2, auto_labels, 10, 50))
print("ac_per_t1f2:{}\nac_ave_t1f2:{}".format(ac_per_t50f2, ac_ave_t50f2))

# the best is averaged_perceptron, T=1, feature set2
print("the best classifier's parameters:(theta, theta_0)={}".format(hw3.averaged_perceptron(auto_data_2, auto_labels, {'T':1})))

# set of only 2 features:
features_3 = [('cylinders', hw3.one_hot),
              ('weight', hw3.standard)]
auto_data_3, auto_labels = hw3.auto_data_and_labels(auto_data_all, features_3)
print("the accuracy based on only 2 features:{}".format(hw3.xval_learning_alg(hw3.averaged_perceptron, auto_data_3, auto_labels, 10, 1)))
'''

print("-------------------------------review data analysis---------------------------------")
#-------------------------------------------------------------------------------
# Review Data
#-------------------------------------------------------------------------------
# Returns lists of dictionaries.  Keys are the column names, 'sentiment' and 'text'.
# The train data has 10,000 examples
review_data = hw3.load_review_data('reviews.tsv')

# Lists texts of reviews and list of labels (1 or -1)
review_texts, review_label_list = zip(*((sample['text'], sample['sentiment']) for sample in review_data))

# The dictionary of all the words for "bag of words"
dictionary = hw3.bag_of_words(review_texts)

# The standard data arrays for the bag of words
review_bow_data = hw3.extract_bow_feature_vectors(review_texts, dictionary)
review_labels = hw3.rv(review_label_list)
print('review_bow_data and labels shape', review_bow_data.shape, review_labels.shape)

#-------------------------------------------------------------------------------
# Analyze review data
#-------------------------------------------------------------------------------

# Your code here to process the review data
'''
for t in [1, 10, 50]:
    for learner in [hw3.perceptron, hw3.averaged_perceptron]:
        print("ac_{}_t{}:{}".format(str(learner), t, hw3.xval_learning_alg(learner, review_bow_data, review_labels, 10, t)))
'''

# the best algorithm and T is (ave, 10)
# 5.2A-B)
'''
th, th0 = hw3.averaged_perceptron(review_bow_data, review_labels, {'T':10})
th_index_sorted = np.argsort(th, axis=0)
top10_pos = th_index_sorted[-10:, :]
top10_neg = th_index_sorted[0:10, :]
dictionary_reversed=hw3.reverse_dict(dictionary)
top10_pos_words=[]
top10_neg_words=[]
for i in range(10):
    top10_pos_words.append(dictionary_reversed[top10_pos[i][0]])
    top10_neg_words.append(dictionary_reversed[top10_neg[i][0]])
print(top10_pos_words, top10_neg_words, sep='\n')
'''
# 5.2C)
th, th0 = hw3.averaged_perceptron(review_bow_data, review_labels, {'T':10})
margins_sorted = np.argsort(review_labels*(np.dot(th.T, review_bow_data)+np.repeat(th0, review_bow_data.shape[1], axis = 1)))
top_pos_review_ind=margins_sorted[0][-1]
top_neg_review_ind=margins_sorted[0][0]
print("the most positive review:"+review_texts[top_pos_review_ind]+'\n'+\
      "the most negative review:"+review_texts[top_neg_review_ind])
print("-------------------------------mnist data analysis---------------------------------")
#-------------------------------------------------------------------------------
# MNIST Data
#-------------------------------------------------------------------------------
"""
Returns a dictionary formatted as follows:
{
    0: {
        "images": [(m by n image), (m by n image), ...],
        "labels": [0, 0, ..., 0]
    },
    1: {...},
    ...
    9
}
Where labels range from 0 to 9 and (m, n) images are represented
by arrays of floats from 0 to 1
"""
mnist_data_all = hw3.load_mnist_data(range(10))

print('mnist_data_all loaded. shape of single images is', mnist_data_all[0]["images"][0].shape)

# HINT: change the [0] and [1] if you want to access different images
#d=[]
#for i in range(10):
#    d.append(mnist_data_all[i]["images"])
#d0 = mnist_data_all[0]["images"]
#d1 = mnist_data_all[1]["images"]
#y0 = np.repeat(-1, len(d[0])).reshape(1,-1)#'-1' is unspecified value
#y1 = np.repeat(1, len(d[1])).reshape(1,-1)#'reshape(1, -1)' means making a new shape with 1 row
# data goes into the feature computation functions
#data = np.vstack((d[0], d[1]))
# labels can directly go into the perceptron algorithm
#labels = np.vstack((y0.T, y1.T)).T

def rv(value_list):
    return np.array([value_list])

def cv(value_list):
    return np.array([value_list]).T

def raw_mnist_features(x):
    """
    @param x (n_samples,m,n) array with values in (0,1)
    @return (m*n,n_samples) reshaped array where each entry is preserved
    """
    n_samples, m, n = x.shape
    return np.reshape(x, (n_samples, m*n)).T

def row_average_features(x):
    """
    This should either use or modify your code from the tutor questions.

    @param x (n_samples,m,n) array with values in (0,1)
    @return (m,n_samples) array where each entry is the average of a row
    """
    return np.transpose(np.mean(x, axis=2, keepdims=False), (1, 0))


def col_average_features(x):
    """
    This should either use or modify your code from the tutor questions.

    @param x (n_samples,m,n) array with values in (0,1)
    @return (n,n_samples) array where each entry is the average of a column
    """
    return np.transpose(np.mean(x, axis=1, keepdims=False), (1, 0))


def top_bottom_features(x):
    """
    This should either use or modify your code from the tutor questions.

    @param x (n_samples,m,n) array with values in (0,1)
    @return (2,n_samples) array where the first entry of each column is the average of the
    top half of the image = rows 0 to floor(m/2) [exclusive]
    and the second entry is the average of the bottom half of the image
    = rows floor(m/2) [inclusive] to m
    """
    n_samples, m = (x.shape[0], x.shape[1])
    #return cv([np.mean(x[:m//2,]), np.mean(x[m//2:,])])
    return np.array([[np.mean(x[i, :m//2,]), np.mean(x[i, m//2:,])]  
                     for i in range(n_samples)]).T

# use this function to evaluate accuracy
#acc = hw3.get_classification_accuracy(raw_mnist_features(data01), labels01)

#-------------------------------------------------------------------------------
# Analyze MNIST data
#-------------------------------------------------------------------------------

# Your code here to process the MNIST data
# extracting images data for distinct numbers(labels)
d=[]
for i in range(10):
    d.append(mnist_data_all[i]["images"])
#6.2A)
'''
acc=[]
for i, j in [(0,1), (2,4), (6,8), (9,0)]:
    y0 = np.repeat(-1, len(d[i])).reshape(1,-1)
    y1 = np.repeat(1, len(d[j])).reshape(1,-1)
    data = np.vstack((d[i], d[j]))# stacking on row vectors
    labels = np.vstack((y0.T, y1.T)).T
    acc.append(hw3.get_classification_accuracy(raw_mnist_features(data), labels))

print(acc)
'''

#6.2B-E)
'''
for i, j in [(0,1), (2,4), (6,8), (9,0)]:
    acc=[]
    y0 = np.repeat(-1, len(d[i])).reshape(1,-1)
    y1 = np.repeat(1, len(d[j])).reshape(1,-1)
    data = np.vstack((d[i], d[j]))
    labels = np.vstack((y0.T, y1.T)).T
    for feature_fun in [row_average_features, col_average_features, top_bottom_features]:
        acc.append(hw3.get_classification_accuracy(feature_fun(data), labels))
    print("accuracy({}vs{}):{}".format(i, j, acc))
'''

#6.2G)
# we compare 3 with 4, using row_average_features
'''
y0 = np.repeat(-1, len(d[3])).reshape(1,-1)
y1 = np.repeat(1, len(d[4])).reshape(1,-1)
data = np.vstack((d[3], d[4]))
labels = np.vstack((y0.T, y1.T)).T
print("accuracy(3vs4, using row_average):{}"\
      .format(hw3.get_classification_accuracy(row_average_features(data), labels)))
'''
