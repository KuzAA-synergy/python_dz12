# 02 Возврат бракованных батончиков

defects = []

while True:
    weight = int(input())
    
    if weight == 0:
        break
        
    if not (40 <= weight <= 50):
        defects.append(weight)

print(list(reversed(defects)))