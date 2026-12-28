a = float(input())
b = float(input())
c = float(input())
if a >= b and a >= c:
    mx = a
elif b >= a and b >= c:
    mx = b
else:
    mx = c
if a <= b and a <= c:
    mn = a
elif b <= a and b <= c:
    mn = b
else:
    mn = c
print(mx, mn)