""" 
The function accepts two parameters: a start year and an end year
print(list_years(1972, 1975)) 
# Should print [1972, 1973, 1974, 1975]

"""

def list_years(beginning, ending):
    lst_years = [year  for year in range(beginning, ending+1)]
    return lst_years

print(list_years(1972, 1975)) 

