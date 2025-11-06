# 04 Странный регулировщик

N = int(input("Количество машин: "))

right_turn = []
left_turn = []

for _ in range(N):
    car_number = int(input("Введите номер автомобиля: "))
    if car_number % 2 == 0:
        right_turn.append(car_number)
    else:
        left_turn.append(car_number)

right_turn.sort()
left_turn.sort(reverse=True)

print(right_turn)
print(left_turn)