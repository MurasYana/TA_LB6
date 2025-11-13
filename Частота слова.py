#Реалізувати функцію, що визначає найчастіше слово у тексті.
import string
def mostFrequentWord(text):
    """Визначає найчастіше слово у тексті
    Аргумент - текст зі словами
    Повертає найчастіше слово у нижньому регістрі
    """
    try:
        # Перевірка на порожній текст
        if not text:
            return None
        # Розбиття на слова та приведення до нижнього регістру
        text = ''.join(' ' if char in string.punctuation else char for char in text)
        words = [word.lower() for word in text.split()]
        # Перевірка чи є слова
        if not words:
            return None
        # Підрахунок частоти слів (компрехеншин)
        word_count = {word: words.count(word) for word in set(words)}
        # Пошук слова з максимальною частотою
        return max(word_count, key=word_count.get)
    
    except Exception:
        print("Помилка: ", Exception)
        return None


# Тести
print("Тест 1:")
text1 = "привіт світ, привіт всім! привіт - друзі"
result = mostFrequentWord(text1)
print("Текст: ", text1)
print("Найчастіше слово: ", result)

print("Тест 2:")
text2 = "Python - це мова програмування. Python дуже популярна мова"
result = mostFrequentWord(text2)
print("Текст: ", text2)
print("Найчастіше слово: ", result)

print("Тест 3 (порожній текст):")
result = mostFrequentWord("")
print("Результат: ", result)

print("Тест 4 (символ):")
result = mostFrequentWord("a, a, a, b, b, c")
print("Результат: ", result)