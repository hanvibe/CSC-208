#Problem 2
import random

matrix1 = []
for i in range(3):
    row = []
    for j in range(4):
        row.append(random.randint(1,20))
    matrix1.append(row)

matrix2 = []
for i in range(4):
    row = []
    for j in range(5):
        row.append(random.randint(1, 20))
    matrix2.append(row)

result = []
for i in range(3):
    row = []
    for j in range(5):
        row.append(0)
    result.append(row)

for i in range(3):
    for j in range(5):
        for k in range(4):
            result[i][j] += matrix1[i][k] * matrix2[k][j]

print("\n 3x4 Matrix")
for row in matrix1:
    print(row)

print("\n 4x5 Matrix")
for row in matrix2:
    print(row)

print("\n Product Matrix")
for row in result:
    print(row)

    