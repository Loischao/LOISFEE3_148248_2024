import numpy as np

arrayA = np.array([[1,2],
                   [3,4]])
arrayB = np.array([[5,6],
                   [7,8]])

print("arrayA:")
print(arrayA)
print("arrayB:")
print(arrayB)

#Elementwise addition
print("arrayA + arrayB:")
print(arrayA + arrayB)

#Elementwise multiplication
print("arrayA * arrayB:")
print(arrayA * arrayB)

#Matrix product A @ B
arrayC = arrayA @ arrayB
print("arrayA @ arrayB:")
print(arrayC)