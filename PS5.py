import numpy as np

A=np.array([[1,2,3],[4,5,6]])
B=np.array([[6,5,4],[3,2,1]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)

print("\nAddition (A + B):\n", A + B)
print("\nSubtraction (A - B):\n", A - B)
print("\nMultiplication (A * B):\n", A * B)  # Element-wise multiplication
print("\nDivision (A / B):\n", A / B)
print("\nPower (A ** 2):\n", A ** 2)

# Using NumPy Built-in Functions
print("\nZeros matrix (2x3):\n", np.zeros((2, 3)))
print("\nOnes matrix (3x2):\n", np.ones((3, 2)))

# Shape and Reshape
print("\nShape of A:", A.shape)

reshaped_A = A.reshape((3, 2))  # reshape 2x3 → 3x2
print("Reshaped A (3x2):\n", reshaped_A)

# Using arange()
arr = np.arange(1, 10)  # Creates array [1 2 3 4 5 6 7 8 9]
print("\nArray using arange(1, 10):\n", arr)

reshaped_arr = arr.reshape((3, 3))
print("\nReshaped array (3x3):\n", reshaped_arr)