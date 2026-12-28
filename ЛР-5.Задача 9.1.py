x = float(input())
eps = float(input())

y = 1.0
while True:
    z = 0.5 * (y + x / y)
    if abs(z - y) < eps:
        y = z
        break
    y = z
print(y)