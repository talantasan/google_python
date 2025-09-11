""" 
The groups_per_user function receives a dictionary, which contains group names with the list of users. 
Users can belong to multiple groups. 
Fill in the blanks to return a dictionary with the users as keys and a list of their groups as values. 
"""
groups = {"local": ["admin", "userA"],
		"public":  ["admin", "userB"],
		"administrator": ["admin"] }


def user_groups(dict_group):
    new_groups = {}
    for departments, users in groups.items():
        for user in users:
            if user in new_groups:
                new_groups[user] = new_groups[user] + [departments]
            else:
                new_groups[user] = [departments]
    return new_groups
output = user_groups(groups)
print(output)