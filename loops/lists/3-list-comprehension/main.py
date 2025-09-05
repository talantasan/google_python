multiplies = [x * 7 for x in range(1, 11)]

print(multiplies)

languages = ["Python", "Perl", "Ruby", "Go", "Java", "C"]

lengths = [len(language) for language in languages]
print(lengths)

z = [i for i in range(1, 101) if i % 3 == 0]
print(z)

numbers = [(1, 2, 4) for _ in range(5)]
print(numbers)

lst_10s = [x for x in range(1, 101) if x % 10 == 0]
print(lst_10s)


