import numpy as np

S = [0, 1, 2, 3]
A = {'b':0, 'c':1}
Q = np.zeros((len(S), len(A)))
alpha = 0.5; gamma = 0.9

experience = [(0, 'b', 0), #t = 0
              (2, 'b', 0),
              (3, 'b', 2),
              (0, 'b', 0), #t = 3
              (2, 'b', 0),
              (3, 'c', 2),
              (0, 'c', 0), #t = 6
              (1, 'b', 1),
              (0, 'b', 0),
              (2, 'c', 0), #t = 9
              (3, 'c', 2),
              (0, 'c', 0),
              (1, 'c', 1), #t = 12
              (0, 'c', 0),
              (2, 'b', 0),
              (3, 'b', 2), #t = 15
              (0, 'b', 0),
              (2, 'c', 0),
              (3, '', 0), #t = 18
              ]

print('time = initial:', Q, sep='\n', end='\n\n')

for t in range(len(experience)-1):
    s, a, r = experience[t]
    s_new = experience[t+1][0]
    a_index = A[a]
    Q[s, a_index] = (1-alpha)*Q[s, a_index] + alpha*(r + gamma*np.max(Q[s_new:s_new+1, :]))   
    print('time = {}:'.format(t), Q, sep='\n', end='\n\n')