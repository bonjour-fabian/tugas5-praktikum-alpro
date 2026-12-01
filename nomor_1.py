def sigma(f, awal, akhir):
    if awal > akhir:
        return 0
    total = 0
    for i in range(awal, akhir + 1):
        total += f(i)
    return total

print(sigma(lambda i: i, 1, 4))
print(sigma(lambda i: i ** 2, 1, 4))
print(sigma(lambda i: 1 / i, 1, 4))
print(sigma(lambda i: 2 ** i, 1, 4))