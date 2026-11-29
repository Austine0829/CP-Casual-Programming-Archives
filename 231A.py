# My solution
l = int(input())
votes = 0

for _ in range(l):
    i = input().replace(" ", "")
    s = int(i[0]) + int(i[1]) + int(i[-1])

    if s >= 2:
        votes += 1

print(votes)

# AI generated solution
n = int(input())

count = 0

for i in range(n):
    a, b, c = map(int, input().split())

    if a + b + c >= 2:
        count += 1

print(count)
