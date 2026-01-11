# Сейчас мы с вами сделаем более простой вариант калькулятора для чайников
# xxxxDDDDD

print('Хочешь посчитать?')
motion = print('Какое действие?')

a = float(print('Введи любое число'))
b = float(print('Введи любое число'))

if motion == "+":
    c = a + b
    print('Результат:' + str(c))
elif motion == "-":
    c = a - b
    print('Результат:' + str(c))
elif motion == "*":
    c = a * b
    print('Результат:' + str(c))
elif motion == "/":
    c = a / b
    print('Результат:' + str(c))
elif motion == "**":
    c = a ** b
    print('Результат:' + str(c))
else:
    print('ХЕХХЕХЕХЕХЕ ГОТОВОВОВОВО')