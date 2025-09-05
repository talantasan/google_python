def factorial(n):
    if n < 2:
        return 1
    return n * factorial(n-1) 


print(factorial(4))


def custom(x):
    if x < 2:
        return 1
    return x + custom(x-1)


print(custom(2))