""" 
print(sales_prices("Winter fleece jackets 49.99"))
# Should print "Winter fleece jackets are on sale for $49.99"
"""

def sales_price(text):
    new_string = ""
    price = ""
    
    for count in text:
        if count.isalpha():
            new_string += count
        elif count.isspace():
            new_string += " "    
        else:
            price += count
    return new_string.strip(), price.strip()

str1, pr = sales_price("Winter fleece jackets 49.99")

print(f"{str1} are on sale for ${pr}")
