x = float(input())
y = float(input())
a = (x+1)**2 + y**2 < 1 and x <= 0
b = (-2 <= x <= 0) and (y<= 0) and (y >= -2*x - 4)
if a or b:
    print("Да")
else:
    print("Нет")