class Parni:
    """Ітератор, який перебирає тільки парні елементи списку"""
    
    def __init__(self, data):
        self.data = data
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        while self.index < len(self.data):
            value = self.data[self.index]
            self.index += 1
            if value % 2 == 0:
                return value
        raise StopIteration

print("Ітератор парних елементів:")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
iterator = Parni(numbers)
try:
    while True:
        print(next(iterator))
except StopIteration:
    print("Елементи закінчились!")

