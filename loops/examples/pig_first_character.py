""" 
Create a function that turns text into pig latin. Pig latin is a simple text transformation that 
modifies each word by:

moving the first character to the end of each word;

then appending the letters "ay" to the end of each word.

hello how are you --> # Should be "ellohay owhay reaay ouyay"
"""
def pig_latin(text):
    new_list = text.split(" ")
    result = []
    for t in new_list:
        new_text =t[1:] + t[0]+ "ay"
        result.append(new_text)
    return " ".join(result)

print(pig_latin("python hello"))
print(pig_latin("talant karmyshakov hello"))