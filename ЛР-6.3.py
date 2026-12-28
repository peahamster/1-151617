def F(s):
    a = s.replace(" ", "").lower()
    if a == a[::-1]:
        return "Да"
    else:
        return "Нет"

x = input()
print(F(x))
