animals = "horse sheep goat"

if "sheep" in animals:
    print("yes")


answer = "YES"
if answer.lower() == "yes":
    print("User said yes.")
    
name = "   Talantbek Karmyshakov   " # spaces at the beginning and end. 
name = name.strip() # lstrip and rstrip could also be implemented depending on our need]
print(name)


lst_lastnames = ["Karmyshakov", "julian", "alimov", "hakan"]
for lname in lst_lastnames:
    if lname.endswith("ov"):
        print(lname.capitalize())
        
st1 = "Talant"
st2 = "12345"

print(st1.isnumeric())
print(st2.isnumeric())
        

st3 = "John Duranus, Almeida Leiteus, Kaka Maron, Julius Cesar"

st3_lst = st3.split(", ")
print(st3_lst)

print(st3.count("us"))

for i in range(10, 10000+1000, 1000):
    print(f'{i:>5} F | ')

