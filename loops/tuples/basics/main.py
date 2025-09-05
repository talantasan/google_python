my_list = [x for x in range(1, 10)]

print(my_list)

# convert into tuple

my_tuple = tuple(my_list)
print(my_tuple)

# tuples with mutable objects
t2 = (1, 2, 3, ['a', 'b', 'c'])

t2[3][1] = 'x'
print(t2)

t4 = tuple(x for x in range(1, 101) if x % 3 == 0)
print(t4)

# One of the most useful aspects of tuples in Python is their ability to return multiple values from a function. 

def calculate_numbers(a, b):
    return a + b, a - b, a * b

result = calculate_numbers(2, 3)

my_add, my_subtr, my_multip = calculate_numbers(3, 4)
print(result)
print(type(result))
print(my_add)
print(my_multip)
print(my_subtr)
