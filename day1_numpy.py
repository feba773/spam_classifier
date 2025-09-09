#!/usr/bin/env python
"""Day 1 — NumPy basics"""
import numpy as np

# 1) Create a 1D array
arr = np.array([1, 2, 3, 4, 5])
print("1D array:", arr)
print("Shape:", arr.shape)
print("Mean:", arr.mean())
print("Sum:", arr.sum())
print("-" * 40)

# 2) Create a 2D array (matrix)
mat = np.array([[1, 2, 3],
                [4, 5, 6]])
print("2D matrix:\n", mat)
print("Shape:", mat.shape)
print("Transpose:\n", mat.T)
print("-" * 40)

# 3) Element-wise operations
print("mat + 10:\n", mat + 10)
print("mat * 2:\n", mat * 2)
print("-" * 40)

# 4) Matrix multiplication (2x3) dot (3x1) -> (2x1)
vec = np.array([[1],
                [0],
                [1]])
product = mat.dot(vec)
print("Matrix dot vector:\n", product)
# quick check
assert product.shape == (2, 1)
print("All NumPy checks passed! ✅")