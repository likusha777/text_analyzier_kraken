text = input("введите текст: ")
words = text.split()
avg_len = sum(len(word) for word in text.split()) / len(text.split())

print(f"длина текста {len(text)}")
print(f"кол-во слов {len(words)}")
print("cредняя длина слова:", avg_len)
print('........................')
print("анализ завершен")