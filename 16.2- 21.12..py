n = int(input( ))
mini = 30000
for i in range(1 , n + 1):
    s = int(input( ))
    if s % 10 == 4 and s < mini:
        mini = s
print(mini)
    
