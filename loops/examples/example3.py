""" This function accepts a list name and a list of elements, and returns
a string with the format: "The "list_name" list includes: element1, 
element2, element3". 

"Printers", ["Color Printer", "Black and White Printer", "3-D Printer"]

"""

def list_elements(list_name, elements):
    return (list_name + " list includes " + ", ".join(elements)).strip()

print(list_elements("Printers", ["Color Printer", "Black and White Printer", "3-D Printer"]))
