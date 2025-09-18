'''Neural networks use matrix multiplication for predictions.
Suppose we have:
Inputs (features): X = [[1, 2]]
Weights: W = [[0.1, 0.2], [0.3, 0.4]]
Bias: b = [0.5, 0.6]'''
import numpy as np
X = np.array([[1, 2]])
W = np.array([[0.1, 0.2],
              [0.3, 0.4]])
b = np.array([0.5, 0.6])


output = X * W + b
print("Neural Net Output:", output)