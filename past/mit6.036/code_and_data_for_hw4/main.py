import numpy as np

# 1A-F
'''
def margin_single(datapoint, label, th, th0):
    return label*((((th.T)@datapoint)+th0)/(np.sum(th*th))**0.5)[0][0]

data = np.array([[1, 2, 1, 2, 10, 10.3, 10.5, 10.7], 
                 [1, 1, 2, 2, 2, 2, 2, 2]])
labels = np.array([[-1, -1, 1, 1, 1, 1, 1, 1]])
blue_th = np.array([[0, 1]]).T
blue_th0 = -1.5
red_th = np.array([[1, 0]]).T
red_th0 = -2.5

print("format: s_sum s_min s_max")
d, n = data.shape
red_margins = []
for i in range(n):
    red_margins.append(margin_single(data[:, i:i+1], labels[0][i], 
                                     red_th, red_th0))
red_s_sum = sum(red_margins)
red_s_min = min(red_margins)
red_s_max = max(red_margins)
print('red:', red_s_sum, red_s_min, red_s_max)

blue_margins = []
for i in range(n):
    blue_margins.append(margin_single(data[:, i:i+1], labels[0][i], 
                                      blue_th, blue_th0))
blue_s_sum = sum(blue_margins)
blue_s_min = min(blue_margins)
blue_s_max = max(blue_margins)
print('blue:', blue_s_sum, blue_s_min, blue_s_max)
'''

# 3B:
'''
def hinge_loss_fun(margins, margin_ref):
    _, n = margins.shape
    loss = np.zeros((1, n))
    for i in range(n):
        margin_single =margins[0][i]
        if margin_single<margin_ref:
            loss[0][i]=1-margin_single/margin_ref
        else: loss[0][i]=0
    return loss

data = np.array([[1.1, 1, 4],[3.1, 1, 2]])
labels = np.array([[1, -1, -1]])
th = np.array([[1, 1]]).T
th0 = -4
d, n=data.shape
margin_ref = 2**0.5/2
margins = labels*(((th.T)@data)+th0)/(np.sum(th*th))**0.5
print(margins)
hinge_loss=hinge_loss_fun(margins, margin_ref)
print(hinge_loss)
'''

# 6.1-3:
def gd(f, df, x0, step_size_fn, max_iter):
    fs=[f(x0)]
    xs=[x0]
    x_old=x0.copy()
    for t in range(max_iter):
        x_new = x_old - step_size_fn(t)*df(x_old)
        xs.append(x_new)
        fs.append(f(x_new))
        x_old=x_new.copy()
    return x_new, fs, xs
# formal solution:
'''
def gd(f, df, x0, step_size_fn, max_iter):
    prev_x = x0
    fs=[]; xs = []
    for i in range(max_iter):
        prev_f, prev_grad = f(prev_x), df(prev_x)
        fs.append(prev_f); xs.append(prev_x)
        if i == max_iter-1:
            return prev_x, fs, xs
        step = step_size_fn(i)
        prev_x = prev_x - step*prev_grad
'''

def num_grad(f, delta=0.001):
    def df(x):
        d,n = x.shape
        grad = np.zeros((d, n))
        for i in range(d):
            delta_m = np.zeros((d, n))
            delta_m[i][0] = delta
            grad[i][0] = (f(x+delta_m)-f(x-delta_m))/(2*delta)  
        return grad
    return df

# formal solution:
'''
def num_grad(f, delta = 0.001):
    def df(x):
        g = np.zeros(x.shape)
        for i in range(x.shape[0]):
            xi = x[i,0]
            x[i,0]=xi-delta
            fxm=f(x)
            x[i,0]=xi+delta
            fxp=f(x)
            x[i,0]=xi # change the value back(keep input x unmodified)
            g[i,0]=(fxp-fxm)/(2*delta)
        return g
    return df
'''

def minimize(f, x0, step_size_fn, max_iter):
    df = num_grad(f)
    return gd(f, df, x0, step_size_fn, max_iter)

# 7.1-3:
def hinge(v):
    return np.where(1-v>0, 1-v, np.zeros(v.shape))
def hinge_loss(x, y, th, th0):
    v = y*((th.T)@x+th0)
    return hinge(v)
def svm_obj(x, y, th, th0, lam):
    d, n = x.shape
    ave_loss = np.sum(hinge_loss(x, y, th, th0))/n
    return ave_loss + lam*(np.sum(th*th))
# formal implementation:
'''
def svm_obj(x, y, th, th0, lam):
    return (np.mean(hinge_loss(x, y, th, th0))\
            + lam*np.linalg.norm(th)**2)
'''

def d_hinge(v):
    return np.where(1-v>0, -1, np.zeros(v.shape))
def d_hinge_loss_th(x, y, th, th0):
    v = y*((th.T)@x+th0)
    return d_hinge(v)*(y*x)
def d_hinge_loss_th0(x, y, th, th0):
    v = y*((th.T)@x+th0)
    return d_hinge(v)*y
def d_svm_obj_th(x, y, th, th0, lam):
    return np.mean(d_hinge_loss_th(x, y, th, th0), axis=1, keepdims=True) + 2*lam*th
def d_svm_obj_th0(x, y, th, th0, lam):
    return np.mean(d_hinge_loss_th0(x, y, th, th0), axis=1, keepdims=True)
def svm_obj_grad(X, y, th, th0, lam):
    return np.vstack((d_svm_obj_th(X, y, th, th0, lam), 
                    d_svm_obj_th0(X, y, th, th0, lam)))

def batch_svm_min(data, labels, lam):
    def svm_min_step_size_fn(i):
        return 2/(i+1)**0.5
    parameters_init = np.zeros((data.shape[0]+1, 1))
    
    def f(th):
        return svm_obj(data, labels, th[:-1, :], th[-1:, :], lam)
    def df(th):
        return svm_obj_grad(data, labels, th[:-1,:], th[-1:,:], lam)
    x, fs, xs = gd(f, df, parameters_init, svm_min_step_size_fn, 10)
    return x, fs, xs