# 03 Список цифр числа

number = int(input("Введите число: "))
digits = []

while number > 0:
#    digits.append(number % 10)
    digits.insert(0, number % 10)
    number //= 10

#print(list(reversed(digits)))
print(digits)