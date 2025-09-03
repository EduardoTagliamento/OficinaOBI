S = int(input())
A = input()
B = input()

iA = int(A)
iB = int(B)

T = 0
for i in range (iA, iB+1):
    tt = 0
    num = str(i)
    for j in range (0, len(num)):
        tt = tt + int(num[j])
    if tt == S:
        T = T + 1
print (T)
