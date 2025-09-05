""" 
This function returns the total time, with minutes represented as 
decimals (example: 1 hour 30 minutes = 1.5), for all end user time
spent accessing a server in a given day. 

"EndUser1": 2.25, "EndUser2": 4.5, "EndUser3": 1, "EndUser4": 3.75, "EndUser5": 0.6, "EndUser6": 8

"""

def total_time(Server):
    total_time = 0.0
    
    for v in Server.values():
        total_time += v
    
    return total_time

FileServer = {"EndUser1": 2.25, "EndUser2": 4.5, "EndUser3": 1, "EndUser4": 3.75, "EndUser5": 0.6, "EndUser6": 8}

print(total_time(FileServer))

