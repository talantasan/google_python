def new_try(x):
    if x < 2:
        return x
    return x * new_try(x-1)

print(new_try(4))


def check_password(s1):
    if s1 == "12345":
        return True
    return False
    
print(check_password("Talant"))
print(check_password("12345"))


