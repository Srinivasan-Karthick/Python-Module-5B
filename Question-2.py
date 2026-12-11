import numpy as np

x = np.array([[10, 25, 30], [40, 15, 60]])
y = np.array([[15, 25, 20], [35, 20, 60]])

indices = np.where(x >= y)

print("Array x:")
print(x)
print("Array y:")
print(y)
print("Indices where x >= y:", indices)
