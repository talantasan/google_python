""" The add_prices function returns the total price of all of the groceries in the  dictionary. 
Fill in the blanks to complete this function. """

groceries = {"bananas": 1.56, "apples": 2.50, "oranges": 0.99, "bread": 4.59, 
	"coffee": 6.99, "milk": 3.39, "eggs": 2.98, "cheese": 5.44}

def add_prices(dict_groceries):
    sum = 0
    for price in dict_groceries.values():
        sum += price
    return round(sum, 2)

print(type(add_prices(groceries)))
print(add_prices(groceries))
        