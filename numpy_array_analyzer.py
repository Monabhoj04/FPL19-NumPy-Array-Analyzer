import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split())))

# 1. Display maximum, minimum and mean
print("Maximum:", arr.max())
print("Minimum:", arr.min())
print("Mean:", round(arr.mean(), 2))

# 2. Display elements at indices 1, 3, 5, ... using slicing
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

# 3. Add 5 to every element using vectorized operation
result = arr + 5
print("Array after adding 5:", result)

# 4. Display the mean with exactly two decimal places
print(f"Mean with 2 decimal places: {arr.mean():.2f}")
