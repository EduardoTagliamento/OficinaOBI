n = int(input())
fa = []
tt = 0
for x in range (0, n):
    num = int(input())
    if (num > 0):
        fa.append(num)
        tt = tt + 1
    else:
        tt = tt - 1
        fa.pop(tt)

so = 0
for x in range (0, len(fa)):
    so = so + fa[x]

print (so)

