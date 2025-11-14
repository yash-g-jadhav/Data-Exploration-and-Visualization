import numpy as np

# Create array using arange()
arr = np.arange(1, 13)  # Creates array [1, 2, 3, ..., 12]
print("Original array:\n", arr)

# Check shape
print("\nShape of arr:", arr.shape)

# Reshape the array
A = arr.reshape(3, 4)
print("\nReshaped to 3x4 matrix (A):\n", A)

# Another reshape example
B = np.arange(13, 25).reshape(3, 4)
print("\nAnother 3x4 matrix (B):\n", B)

# Element-wise operations
print("\nElement-wise addition (A + B):\n", A + B)
print("\nElement-wise subtraction (A - B):\n", A - B)
print("\nElement-wise multiplication (A * B):\n", A * B)
print("\nElement-wise division (A / B):\n", A / B)
print("\nElement-wise power (A ** 2):\n", A ** 2)

# Transpose
print("\nTranspose of A (A.T):\n", A.T)

# Matrix Multiplication (Dot Product)
# For dot product, inner dimensions must match: (3x4) · (4x2)
C = np.arange(1, 9).reshape(4, 2)
print("\nMatrix C (4x2):\n", C)

dot_result = np.dot(A, C)
# or equivalently: dot_result = A @ C

print("\nMatrix Multiplication (A dot C):\n", dot_result)

# Using shape to confirm sizes
print("\nShapes:")
print("A:", A.shape)
print("C:", C.shape)
print("Result (A·C):", dot_result.shape)
