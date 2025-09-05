def is_palindrome(input_string):
    new_string = ""
    reverse_string = ""
    
    for l in input_string:
        if l != " ":
            new_string = new_string + l
            reverse_string = l + reverse_string
            
    if new_string.lower() == reverse_string.lower():
        return True
    return False
    
    
    
print(is_palindrome("Talant Karmyshakov"))
print(is_palindrome("Talat"))