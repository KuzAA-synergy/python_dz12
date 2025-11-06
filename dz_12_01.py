# 01 Фильтр конвейера с батончиками

goods = []

while True:
    weight = int(input())
    
    if weight == 0:
        break
        
    if 40 <= weight <= 50:
        goods.append(weight)

print(goods)
