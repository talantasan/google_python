""" 
This function accepts two variables, each containing a list of years.
A current "recent_first" list contains [2022, 2018, 2011, 2006].
An older "recent_last" list contains [1989, 1992, 1997, 2001].
The lists need to be combined with the years in chronological order.
"""

recent_first = [2022, 2018, 2011, 2006]
recent_last = [1989, 1992, 1997, 2001]

def record_profit_years(first, last):
    first.reverse()
    last.extend(first)
    return last

sorted_recent_years = record_profit_years(recent_first, recent_last)
print(sorted_recent_years)