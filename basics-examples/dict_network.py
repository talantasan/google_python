""" 
# The network() function accepts a dictionary "servers" as a parameter.
# Call the "network" function with the dictionary. 
print(network({"Domain Name Server":"8.8.8.8", "Gateway Server":"192.168.1.1", "Print Server":"192.168.1.33", "Mail Server":"192.168.1.190"}))

# Should print:
# The IP address of the Domain Name Server server is 8.8.8.8
# The IP address of the Gateway Server server is 192.168.1.1
# The IP address of the Print Server server is 192.168.1.33
# The IP address of the Mail Server server is 192.168.1.190
"""

network_info = {"Domain Name Server":"8.8.8.8", "Gateway Server":"192.168.1.1", 
                "Print Server":"192.168.1.33", "Mail Server":"192.168.1.190"}

def network(nt_dict):
    for keys, vals in nt_dict.items():
        print(f"The IP address of the {keys} is {vals}")
        
        
network(network_info)