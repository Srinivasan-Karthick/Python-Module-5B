import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
print("Enter the elements row-wise (space-separated):")
elements = [list(map(int, input().split())) for _ in range(rows)]

arr = np.array(elements)
sorted_arr = np.sort(arr, axis=0)

print("Original 2D Array:")
print(arr)
print("Column-wise Sorted Array:")
print(sorted_arr)
