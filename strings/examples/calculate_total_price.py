# Here are the items in the customer's basket. Each item is a tuple
# of (item name, weight, price per pound).
#
basket = [
    ("Peaches", 3.0, 2.99),
    ("Pears", 5.0, 1.66),
    ("Plums", 2.5, 3.99)
]

total_price = 0.00

for item in basket:
    fruit, weight, unit_price = item
    total_price += weight * unit_price
    
tax_rate = 0.8
tax_amount = total_price * tax_rate

total = total_price + tax_amount

print(f"Subtotal: {total_price:14.2f}")
print(f"Sales tax: {tax_amount:14.2f}")
print(f"Total price: {total:14.3f}")


