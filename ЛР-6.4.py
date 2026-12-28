def F(s1 , s2):
    if s2 in s1:
        return "Да"
    else:
        return "Нет"
ss1 = input()
ss2 = input()
print(F(ss1 , ss2))