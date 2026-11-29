# My solution
l = int(input())

for i in range(l):
    t = input()
    tl = len(t)

    if tl > 10:
        print(f"{t[0]}{tl - 2}{t[tl-1]}")
    else:
        print(t)

# AI generated solution
n = int(input())

for _ in range(n):
    word = input().strip()

    if len(word) > 10:
        print(word[0] + str(len(word) - 2) + word[-1])
    else:
        print(word)
