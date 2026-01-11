maxy = 1
b = False
n = int(input())
for i in range(n):
    a = int(input())
    if a > maxy:
        maxy = a
    if a < 30:
        b = True
print(maxy)
if b == True:
    print('YES')
else:
    print('NO')
    
