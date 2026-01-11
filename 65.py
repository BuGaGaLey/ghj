# Ща сделаю игру))))
number = 23
running = True
while running:
    guess = int(input('"Введите любое число" - это игра'))

    if guess == number:
        print('Харош, выиграл!')
        running = False # цикл while over
    elif guess <= number:
        print('Число меньше загаданного')
    else:
        print('Больше загаданного')
else:
    print('Ты прям Джозеф Джостар!!!')
# творческая площадка
print('"Необъятный океан" \n  ван лав')

