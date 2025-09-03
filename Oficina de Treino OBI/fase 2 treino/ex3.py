L = list(map(int, input().split()))
A = L[0]
B = L[1]

x1 = 2 * B - A
x2 = 2 * A - B

if x1 >= x2:
    print (x2)
else:
    print (x1)