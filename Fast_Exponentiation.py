def fast_pow(base, exp):
    result = 1
    while exp > 0:
        if exp % 2 == 1:
            result *= base
        base *= base
        exp //= 2
    return result

b = int(input("Base: "))
e = int(input("Exponent: "))
print(f"{b}^{e} = {fast_pow(b, e)}")