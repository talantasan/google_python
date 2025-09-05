def count_letters(text):
    result = {}
    
    for letter in text:
        if letter not in result:
            result[letter] = 1
        else:
            result[letter] += 1
    return result

print(count_letters("talant"))
print(count_letters("samara"))
print(count_letters("aaaaaa"))
print(count_letters("karmyshakov"))