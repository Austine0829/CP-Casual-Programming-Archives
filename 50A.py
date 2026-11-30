# My solution
m, n = map(int, input().split())
max = 0

for o in range(1, m * n, 2):
    max += 1

print(max)

# AI generated solution
m, n = map(int, input().split())

print((m * n) // 2)
