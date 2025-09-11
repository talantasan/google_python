names = {"Ali": ["Muhammad", "Amir", "Malik"], "Devi": ["Ram", "Amaira"], "Chen": ["Feng", "Li"]}

if "Ali" in names:
    print("Yes")
    
    
a = [1, 2, 3]
b = [10, 20, 30]

print(a + b)


eqs = {"Hard Drives": ["IDE HDDs", "SCSI HDDs"],
        "PC Parts":  ["IDE HDDs", "SCSI HDDs", "High-end video cards", "Basic video cards"], 
        "Video Cards": ["High-end video cards", "Basic video cards"]}

new_dict = {}
for keys, vals in eqs.items():
        # print(keys, "-->", vals)
        for val in vals:
            if val in new_dict:
                new_dict[val] = new_dict[val] + [keys]
            else:
                new_dict[val] = [keys]


print(new_dict)