import random
number = random.randint(0, 5)
print("Згенероване число:", number)
try:
    result = 10 / number
    print("Результат ділення:", result)
except ZeroDivisionError:
    print("Помилка: ділення на 0!")
