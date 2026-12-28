def calc_y(y, x, eps):
    z = 0.5 * (y + x / y)
    if abs(z - y) < eps:
        return z
    return calc_y(z, x, eps)

x = float(input())
eps = float(input())
print(calc_y(1.0, x, eps))