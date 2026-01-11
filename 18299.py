r = int(input())
count = 0
for i in range(1, r + 1):
    g = int(input())
    if g % 3 == 10 and g % 10 == 2:
        count += 1
print(count)