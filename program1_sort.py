def is_ukrainian(word):
    for ch in word.lower():
        if 'а' <= ch <= 'я' or ch in 'іїєґ':
            return True
    return False


def sort_key(word):
    # 0 — українські, 1 — латинські
    language_priority = 0 if is_ukrainian(word) else 1
    return (language_priority, word.lower())


words = [
    'English',
    'інформація',
    'android',
    'Windows',
    'Добрий день',
    'матриця',
    'актова зала',
    'біоресурси',
    'єдиний',
    'Інженерія',
    'Їжа',
    'кава'
]

print("Заданий список:")
print(words)

sorted_words = sorted(words, key=sort_key)

print("\nВідсортований список:")
print(sorted_words)