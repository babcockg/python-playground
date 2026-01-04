import numpy as np

# Create a 1D array
arr1 = np.array([1, 2, 3, 4, 5])
print("1D Array:", arr1)

# Create a 2D array (matrix)
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print("2D Array:\n", arr2)

# Create an array of zeros
zeros_arr = np.zeros((2, 3))
print("Zeros Array:\n", zeros_arr)

# Create an array of ones
ones_arr = np.ones((3, 2))
print("Ones Array:\n", ones_arr)

# Create an array with a range of values
range_arr = np.arange(0, 10, 2) # Start, Stop (exclusive), Step
print("Range Array:", range_arr)

# Create an array with evenly spaced values
linspace_arr = np.linspace(0, 100, 9) # Start, Stop, Number of elements
print("linspace Array:", linspace_arr)
