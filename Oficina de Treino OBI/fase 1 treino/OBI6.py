N = int(input())
T = input()
p = 0
m = 0
for i in range (0, 2*N, 2):
    if (T[i] == '1'):
        p = p + 1
    else:
        m = m + 1
P = int(input())
M = int(input())
if (p > P or m > M):
    print ('N')
else:
    print ('S')