""" This function receives a dictionary, which contains resource 
categories (keys) with a list of available resources (values) for a 
company's IT Department. The resources belong to multiple categories.
The function should reverse the keys and values to show which 
categories (values) each resource (key) belongs to.  """

eqs = {"Hard Drives": ["IDE HDDs", "SCSI HDDs"],
        "PC Parts":  ["IDE HDDs", "SCSI HDDs", "High-end video cards", "Basic video cards"], 
        "Video Cards": ["High-end video cards", "Basic video cards"]}

def reverse_eqs(dict_to_reverse):
    new_dict = {}
    
    for keys, vals in dict_to_reverse.items():
        for val in vals:
            if val in new_dict:
                new_dict[val] = new_dict[val] + [keys]
            else:
                new_dict[val] = [keys]       
    return new_dict

print(reverse_eqs(eqs))


