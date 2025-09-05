# This block of code changes the year on a list of dates.
# The "years" list is given with existing elements. 
years = ["January 2023", "May 2025", "April 2023", "August 2024", 
         "September 2025", "December 2023"]

updated_years = []


for year in years:
    if year.endswith("2023"):
        updated  = year.replace("2023", "2024")
        updated_years.append(updated)
    else:
        updated_years.append(year)
        
print(updated_years)

new_update_years = [year.replace("2023", "2024") if year[-4:] == '2023' else year for year in years ]
print(updated_years)
