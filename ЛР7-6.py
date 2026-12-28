def f():
    words = input("Строка: ").split()
    print("***".join(sorted(words)))  #сорт список по возрастанию join-скрепляет
    print("+++".join(sorted(words, reverse=True)))  # по убыванию
f()