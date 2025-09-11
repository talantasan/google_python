lst = [s for s in range(2, 8+1) if s%2 == 0]

print(lst)

string = "Talantbek Karmyshakov"
print(string[-11:])
print(string[10:])
print(string.count("aeoi"))

fruits = ["apple", "mango", "peach"]

new_fruits = "+".join(fruits)
print(new_fruits)

def format_phone_num(phone_number):
    area_code = "(" + phone_number[0:3] + ")"
    midd = phone_number[3:6]
    last = "-" + phone_number[-4:]
    
    print(area_code + midd + last)
    
format_phone_num('8325763985')
