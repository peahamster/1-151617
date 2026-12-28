n = int(input())
def fact_rec(k):
    if k <= 1:
        return 1
    return k * fact_rec(k - 1)
print(fact_rec(n))