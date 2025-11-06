def gen(n):
    """Генерує парні числа від 0 до n"""
    for i in range(n):
        if i % 2 == 0:
            yield i

# Використання генератора
print("Парні числа від 0 до 10:")
result = list(gen(11))


print(result)  