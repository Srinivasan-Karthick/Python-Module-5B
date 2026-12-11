import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
print("Enter the 2D array elements row-wise (space-separated):")
elements = [list(map(int, input().split())) for _ in range(rows)]
arr = np.array(elements)

print(f"Enter {rows} elements for the new second column (space-separated):")
new_col = np.array(list(map(int, input().split())))

arr_deleted = np.delete(arr, 1, axis=1)
updated_arr = np.insert(arr_deleted, 1, new_col, axis=1)

print("Original Array:")
print(arr)
print("Updated Array with Replaced Second Column:")
print(updated_arr)
