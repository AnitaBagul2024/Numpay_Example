import numpy as np

X = np.array([[2, 0], [0, 2], [3, 3]])

# Step 1: Mean center
X_centered = X - np.mean(X, axis=0)
print(X_centered)
print("********************************")
# Step 2: Covariance matrix
cov_matrix = np.cov(X_centered.T)
print(cov_matrix)
print("*****************************************")
# Step 3: Eigen decomposition
vals, vecs = np.linalg.eig(cov_matrix)

print("Covariance Matrix:\n", cov_matrix)
print("*****************************************")
print("Eigenvalues:", vals)
print("*****************************************")
print("Eigenvectors:\n", vecs)