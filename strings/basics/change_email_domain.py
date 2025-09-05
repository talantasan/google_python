""" 
This example demostrates string slicing with an example
"""

def email_domain_change(email, new_domain):
    if "@" in email:
        email = email[:email.index("@")+1] + new_domain
    print(email)

email_domain_change("talant@gmail.com", "hotmail.com")
email_domain_change("talant@gmail.com", "yahoo.com")
email_domain_change("talant@gmail.com", "kyrgyz.kg")