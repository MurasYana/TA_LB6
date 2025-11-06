def sum(lst):
    #Якщо список порожній, сума = 0
    if len(lst) == 0:
        return 0
    #Перший елемент + сума решти списку
    else:
        return lst[0] + sum(lst[1:])

numbers = [1, 2, 3, 4, 5]
print("Сума  ",  numbers,  " = ", sum(numbers))  

numbers2 = [10, -5, 3, 8]
print("Сума  ",  numbers2, " = ",  sum(numbers2))  

empty = []
print("Сума  ", empty,  " = ",  sum(empty))