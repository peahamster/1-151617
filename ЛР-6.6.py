a = input().strip()
s1 = a.find(" ")
s2 = a.find(" ", s1 + 1)
print(f"{a[:s1].capitalize()} {a[s1 + 1 : s1 + 2].upper()}.{a[s2 + 1 : s2 + 2].upper()}.")
