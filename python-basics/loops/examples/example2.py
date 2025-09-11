""" This function splits a given string into a list of elements. Then, it
modifies each element by moving the first character to the end of the
element and adds a dash between the element and the moved character.
For example, the element "2two" will be changed to "two-2". Finally,
the function converts the list back to a string, and returns the
new string. 

"1one 2two 3three 4four 5five" --> Should print "one-1 two-2 three-3 four-4 five-5" 
"""

def change_string(given_string):
    new_string = ""
    new_list = given_string.split(" ")
    
    for element in new_list:
        new_string += element[1:] + "-" + element[0] + " "

    return new_string.strip()

print(change_string("1one 2two 3three 4four 5five"))