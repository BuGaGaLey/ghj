g  = int(input())
sum = 0
c = 0
for i in range(g):
    h = int(input())
    if 1 < h < 300:
        sum += h
    if h >= 60:
        c += 1
print(round(sum/g, 1))
if c > 0:
    print('YES')
else:
    print('NO')