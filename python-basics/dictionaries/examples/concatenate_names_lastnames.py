""" 
This function receives a dictionary, which contains common employee 
last names as keys, and a list of employee first names as values. 
The function generates a new list that contains each employees full
name (First_name Last_Name). For example, the key "Garcia" with the 
values ["Maria", "Hugo", "Lucia"] should be converted to a list 
that contains ["Maria Garcia", "Hugo Garcia", "Lucia Garcia"].
"""

names = {"Ali": ["Muhammad", "Amir", "Malik"], "Devi": ["Ram", "Amaira"], "Chen": ["Feng", "Li"]}

def concat_names(dict_names):
    result_list = []
    
    for name, last_name in dict_names.items():
        new = ""
        for count in range(len(last_name)):
            new = name + " " + last_name[count]
            result_list.append(new)
    return result_list

print(concat_names(names))
