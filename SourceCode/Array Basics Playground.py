import numpy as np
# 1 Create a NumPy array
array_1 = np.array([10, 20, 30, 40, 50])
print("Original Array:",array_1)

# 2 Check array shape and size
print("Shape:", array_1.shape)
print("Size:", array_1.size)

# 3 Slice elements (2nd to 4 th)
print("Sliced Array:", array_1[1:4])

# 4 Reshape array (1*5  to 5*1)
reshaped_array =  array_1.reshape(5, 1)
print("\nReshaped Array (5*1):\n", reshaped_array)

# 5 Vectorized operation - multiply all elements bby 2
multiplied_array = array_1 * 2
print("\nArray after Multiplying by 2:", multiplied_array)

# 6 Boolean indexing - values greater than 25
filtered_array = array_1[array_1 > 25]
print("\nValues greater than 25:", filtered_array)

# 7 Statistical operations - mean and sum
mean_value = np.mean(array_1)
sum_value = np.sum(array_1)
print("\nMean:", mean_value)
print("Sum:", sum_value)