
N = int(input())
tel = []
temp = []
tempo = 0
ult = ''

for i in range (0, N):

    X = input()
    num = int(X[2:])
    p = 0
    t = False

    if (ult == 'R' and X[0] != 'T' or ult == 'E' and X[0] != 'T'):
        tempo = tempo + 1

    if (X[0] != 'T'):
        for j in range(0, len(tel)):
            if (tel[j] == num):
                t = True
                p = j

        if (t == False):
            tel.append(num)
            p = len(tel) - 1
            temp.append(0)

    if X[0] == 'R':
        temp[p] = temp[p] + -1 * tempo
        ult = 'R'

    if X[0] == 'E':
        temp[p] = temp[p] + tempo
        ult = 'E'

    if X[0] == 'T':
        tempo = tempo + num
        ult = 'T'

while True:
    t = False
    for i in range (1, len(tel)):
        if (tel[i-1] > tel[i]):
            t = True
            a = tel[i-1]
            b = temp[i-1]
            tel[i-1] = tel[i]
            temp[i-1] = temp[i]
            tel[i] = a
            temp[i] = b
    if (t == False):
        break

for i in range (0, len(temp)):
    if (temp[i] < 0):
        temp[i] = -1

for i in range (0, len(tel)):
    print (f'{tel[i]} {temp[i]}')









