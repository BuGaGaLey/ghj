def func(a, b=5, c=10): #Ключевые аргументы
    print('a равно', a, ', b равно', b, ', а c равно', c)
func(3, 7)
func(25, c=24)
func(c=50, a=100)


def total(a=5, *numbers, **phonebook): #Переменное число параметров
    print('a', a)
#проход по всем элементам кортежа
for single_item in numbers:
    print('single_item', single_item)
#проход по всем элементам словаря
for first_part, second_part in phonebook.items():
    print(first_part,second_part)
print(total(10,1,2,3,Jack=1123,John=2231,Inge=1560))

def total(initial=5, *numbers, extra_number):#Только ключевые параметры, после *numbers extra_numbers становится тоже ключевым параметром)))
    count = initial
    for number in numbers:
        count += number
    count += extra_number
    print(count)
total(10, 1, 2, 3, extra_number=50)
total(10, 1, 2, 3)

def maximum(x, y): # return
    if x > y:
        return x
    elif x == y:
        return 'Числа равны.'
    else:
        return y
print(maximum(2, 3))


def printMax(x, y):
    '''Выводит максимальное из двух чисел.
    Оба значения должны быть целыми числами.'''
x = int(x) # конвертируем в целые, если возможно
y = int(y)
if x > y:
    print(x, 'наибольшее')
else:
    print(y, 'наибольшее')
printMax(3, 5)
print(printMax.__doc__)


