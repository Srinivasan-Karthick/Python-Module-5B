# NumPy Program: Replace the Second Column in a 2D Array

## 🎯 Aim
To write a **NumPy** program that deletes the second column from a given 2D array and inserts a new column at the same position.

## 🧠 Algorithm
1. **Import NumPy**: Start by importing the NumPy library.
2. **Get Input**: Get a 2D NumPy array and a new column (as another array) from the user.
3. **Delete Column**: Use `np.delete()` to remove the second column (index 1) from the original array.
4. **Insert Column**: Use `np.insert()` to insert the new column at the second column's original position.
5. **Display Result**: Print the updated array with the replaced column.

## 🧾 Program

File: [`Question-3.py`](Question-3.py)

```python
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
```

## Output

![Question-3 Output](screenshots/Question-3.png)

## Result

Thus, the NumPy program to replace the second column in a 2D array was executed and verified successfully.
