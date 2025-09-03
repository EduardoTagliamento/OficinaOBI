AB = list(map(int, input().split()))
A = AB[0]
B = AB[1]

respostas = []
ind = 0
matriz = []
for i in range (0, A+1):
    L = list(map(str, input().split()))
    matriz.append(L)

for i in range (0, A):
    inteiro = True
    primeiro = True
    qnt = 0
    valor = matriz[i][-1]
    print (valor)
    for j in range (0, B):
        if isinstance(matriz[i][j], int):
            valor = valor - matriz[i][j]
        else:
            if primeiro:
                pr = matriz[i][j]
            qnt = qnt + 1
        if pr != matriz[i][j]:
            inteiro = False
            continue
    if inteiro:
        v = valor / qnt
        v = int(v)
        respostas.append(f'{matriz[i][j]} {v}')

for i in range (0, B):
    inteiro = True
    for j in range (0, A):
        pr = matriz[0][i]
        if pr != matriz[j][i]:
            inteiro = False
            continue
    if inteiro:
        v = int(matriz[A][i]) / A
        v = int(v)
        respostas.append(f'{matriz[j][i]} {v}')

for i in range (ind, len(respostas)):
    for rep in respostas:
        res = list(map(str, rep.split()))
        rep[1] = int(rep[1])
        for x in range (0, A):
            for y in range (0, B):
                if rep[0] == matriz[A][B]:
                    matriz[A][B] = rep[1]
ind = i




for resposta in respostas:
    print (resposta)






