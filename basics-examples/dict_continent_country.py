def countries(countries_dict):
    result = ""
    # Complete the for loop to iterate through the key and value items 
    # in the dictionary.
    for country in countries_dict.values():
        # Use a string method to format the required string.
        result += country 
    return result

continents_countries = {
    {"Africa": ["Kenya", "Egypt", "Nigeria"], 
     "Asia":["China", "India", "Thailand"], 
     "South America": ["Ecuador", "Bolivia", "Brazil"]}
}

