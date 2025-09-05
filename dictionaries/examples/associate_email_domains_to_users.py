""" 
The email_list function receives a dictionary, which contains domain names as keys, and a list of users as values. 
Fill in the blanks to generate a list that contains complete email addresses (e.g. diana.prince@gmail.com)

"""

data = {"gmail.com": ["clark.kent", "diana.prince", "peter.parker"], 
        "yahoo.com": ["barbara.gordon", "jean.grey"], "hotmail.com": ["bruce.wayne"]}

def domain_association(dict_to_generate):
    user_emails = []
    for keys, vals in data.items():
        for val in vals:
            new = val + "@" + keys
            user_emails.append(new)
    return user_emails

output = domain_association(data)
print(output)                