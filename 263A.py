# My Solution
matrix = []
n = 5
min = 0

for i in range(n):
    a = list(map(int, input().split()))

    matrix.append(a)

if 1 in matrix[0]:
    temp = matrix[1]
    matrix[1] = matrix[0]
    matrix[0] = temp
    min += 1

if 1 in matrix[4]:
    temp = matrix[3]
    matrix[3] = matrix[4]
    matrix[4] = temp
    min += 1

if 1 in matrix[1]:
    temp = matrix[2]
    matrix[2] = matrix[1]
    matrix[1] = temp
    min += 1

if 1 in matrix[3]:
    temp = matrix[2]
    matrix[2] = matrix[3]
    matrix[3] = temp
    min += 1

i = 0

while matrix[2][i] != 1:
    i += 1

if matrix[2][2] != 1:
    while i != 2:
        if i < 2:
            min += 1
            i += 1
        else:
            min += 1
            i -= 1

print(min)

# AI generated solution
for i in range(5):
    row = list(map(int, input().split()))

    if 1 in row:
        column = row.index(1)
        print(abs(i - 2) + abs(column - 2))
        break
