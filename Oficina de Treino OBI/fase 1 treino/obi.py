P = (input())
num = len(P)
total = ""
for x in range(0, num):
    if P[x] == 'a' or P[x] ==  'e' or P[x] ==  'i' or P[x] ==  'o' or P[x] ==  'u':
        total = total + P[x]
    else:
        total = total + P[x]
        if P[x] == 'b' or P[x] ==  'c':
            total = total + 'a'
            if P[x] == 'b':
                total = total + 'c'
            else:
                total = total + 'd'
        elif P[x] == 'd' or P[x] ==  'f' or P[x] ==  'g':
            total = total + 'e'
            if P[x] == 'd':
                total = total + 'f'
            elif P[x] == 'f':
                total = total + 'g'
            else:
                total = total + 'h'
        elif P[x] == 'h' or P[x] ==  'j' or P[x] ==  'k' or P[x] ==  'l':
            total = total + 'i'
            if P[x] == 'h':
                total = total + 'j'
            elif P[x] == 'j':
                total = total + 'k'
            elif P[x] == 'k':
                total = total + 'l'
            else:
                total = total + 'm'
        elif P[x] == 'm' or P[x] ==  'n' or P[x] ==  'p' or P[x] ==  'q' or P[x] ==  'r':
            total = total + 'o'
            if P[x] == 'm':
                total = total + 'n'
            elif P[x] == 'n':
                total = total + 'p'
            elif P[x] == 'p':
                total = total + 'q'
            elif P[x] == 'q':
                total = total + 'r'
            else:
                total = total + 's'
        elif P[x] == 's' or P[x] ==  't' or P[x] ==  'v' or P[x] ==  'w' or P[x] ==  'x' or P[x] ==  'y' or P[x] ==  'z':
            total = total + 'u'
            if P[x] == 's':
                total = total + 't'
            elif P[x] == 't':
                total = total + 'v'
            elif P[x] == 'v':
                total = total + 'w'
            elif P[x] == 'w':
                total = total + 'x'
            else:
                total = total + 'z'
print(f'{total}')