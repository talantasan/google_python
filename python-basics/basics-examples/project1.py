""" 
The “confirm_length” function. This function should return how many characters a string 
contains as long as it has one or more characters, otherwise it will return 0. 
Complete the string operations needed in this function so that input like "Monday" 
will produce the output "6".
"""

def confirm_length(text):
    if len(text) == 0:
        return 0
    return str(len(text))

print(confirm_length("Monday"))