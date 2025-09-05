""" # Call to the function
print(count_words("Catalog item 3523: Organic raw pumpkin seeds in shell"))
# Output should be 9 
"""

sent1 = "Catalog item 3523: Organic raw pumpkin, seeds in shell"

def count_words(sentence):
    # new_word = ""
    list_of_words = []
    only_words = []
    list_of_words = sentence.split()
    
    for word in list_of_words:
        new_word = ""
        for letter in word:
            if letter.isalpha():
                new_word += letter
        only_words.append(new_word)
    
    
    return only_words
print(count_words(sent1))

