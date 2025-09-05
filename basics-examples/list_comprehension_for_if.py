""" 
The function accepts two variable integers through the parameters and
returns all odd numbers between x and y-1.

print(odd_numbers(5, 15)) 
# Should print [5, 7, 9, 11, 13]
"""

def odd_numbers(start, end):
    lst_odds = [start for start in range(start, end) if start % 2 !=0 ]
    
    return lst_odds

print(odd_numbers(5, 15))