# My solution
n = int(input())
count = 0

for _ in range(n):
    i = input().lower()

    if i == "++x" or i == "x++":
        count += 1

    if i == "--x" or i == "x--":
        count -= 1

print(count)

# AI generated solution
n = int(input())

x = 0

for _ in range(n):
    operation = input()

    if "+" in operation:
        x += 1
    else:
        x -= 1

print(x)
