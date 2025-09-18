'''Distance for Classification (k-NN)
Suppose we classify points based on nearest neighbor.
Task: Compute Euclidean distance between x1 = [1, 2] and x2 = [4, 6].'''

import numpy as np
from numpy.linalg import norm
x1 = np.array([1, 2])
x2 = np.array([4, 6])

euclidean_dist = norm(x1 - x2)
print("Euclidean Distance:", euclidean_dist)