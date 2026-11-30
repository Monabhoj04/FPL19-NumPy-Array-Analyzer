# FPL19: NumPy Array Analyzer

## Program
`numpy_array_analyzer.py`

## Description
This program reads a list of integers, creates a NumPy array, and performs the following:
- Displays maximum, minimum and mean
- Displays elements at indices 1, 3, 5, ... using slicing
- Adds 5 to every element using a vectorized operation
- Displays the mean with exactly two decimal places

## Sample Input / Output

### Sample 1
**Input:**
5
10 20 30 40 50
**Output:**
Maximum: 50
Minimum: 10
Mean: 30.0
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
Mean with 2 decimal places: 30.00

### Sample 2 (contains zero and negative numbers)
**Input:**
6
-4 0 7 -2 15 3

**Output:**
Maximum: 15
Minimum: -4
Mean: 3.17
Elements at indices 1, 3, 5, ...: [ 0 -2  3]
Array after adding 5: [ 1  5 12  3 20  8]
Mean with 2 decimal places: 3.17

### Sample 3
**Input:**
4
8 -1 12 0
**Output:**
Maximum: 12
Minimum: -1
Mean: 4.75
Elements at indices 1, 3, 5, ...: [-1  0]
Array after adding 5: [13  4 17  5]
Mean with 2 decimal places: 4.75
