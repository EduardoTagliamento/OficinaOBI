N = int(input())
L = input()

num = []

l = 0
inicio = True
for i in range(0, len(L)):
    if L[i] == ' ':
        l = l + 1
        inicio = True
    else:
        if inicio == True:
            num.append(int(L[i]))
            inicio = False
        else:
            num[l] = num[l]*10 + int(L[i])

tt = 0

if N%2 == 1:

    i = 0
    Cp = 0.0
    Cop = []
    Cu = 0.0
    Cou = []
    while True:
        p = 0 + i
        u = N - 1 - i
        if p == u:
            Cp = Cp + num[p]/2
            Cop.append(num[p])
            Cu = Cu + num[u]/2
            Cou.append(num[p])
            break
        else:
            Cp = Cp + num[p]
            Cop.append(num[p])
            Cu = Cu + num[u]
            Cou.append(num[p])
        i = i + 1
    if Cp == Cu:
        print (tt)
    else:
        tt = tt + 1

