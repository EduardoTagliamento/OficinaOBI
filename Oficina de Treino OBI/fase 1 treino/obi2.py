ent = []

for x in range (0,3):
    ent.append(int(input()))

ma = 0
me = 101

while True:
    t = 0
    for x in range (1,3):
        if (ent[x] > ent[x-1]):
            a = ent[x]
            ent[x] = ent[x-1]
            ent[x-1] = a
            t = t + 1
    if t == 0:
        break

print (ent[1])