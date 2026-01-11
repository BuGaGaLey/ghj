o = int(input( ))
maxy = 0
for i in range( 1, o + 1):
    u = int(input( ))
    if u % 20 == 5 and maxy < u:
        maxy = u
print(maxy)
