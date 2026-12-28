k = int(input())
if k < 0:
    print("Мы не находили грибы, а только теряли")
else:
    if k % 10 == 1 and k % 100 != 11:
        word = "гриб"
    elif k % 10 in (2, 3, 4) and k % 100 not in (12, 13, 14):
        word = "гриба"
    else:
        word = "грибов"
    print(f"Мы нашли в лесу {k} {word}")