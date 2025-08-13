import numpy as np

arr = np.array([1,2,3,4,5])
print("平均:", arr.mean())

mat = np.array([[1,2,3],[4,5,6]])
print("每欄加總:", mat.sum(axis=0))
print("每列加總:", mat.sum(axis=1))