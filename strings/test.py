email = "talant@gmail.com"
new_domain = "yahoo.com"
ind = email.index("@")+1
email = email[:email.index("@")+1] + new_domain
domain = email[ind:]
print(ind, domain, email)


sentence = "Talantbek Karmyshakov"

old = "kov"
new = "tln"

new_string = sentence[:sentence.index("kov")] + new #sentence.index(old)

print(len(old))
print(sentence.endswith("ov"))

print(new_string)

str1 = "It's raining cats and cats"
ct = "cats"
print(str1.rfind(ct))
