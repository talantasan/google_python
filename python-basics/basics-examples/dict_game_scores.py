""" 
The scores() function accepts a dictionary "game_scores" as a parameter.
Create a copy of a dictionary.

Iterate through the values of the new dictionary.

Change each value in the new dictionary, while keeping the same keys. 
"""
game1_scores = {"Arshi": 3, "Catalina": 7, "Diego": 6}

def scores(scores_dict):
    new_game_scores = game1_scores.copy()
    
    for name in scores_dict.keys():
        new_game_scores[name] = 0
        
    return new_game_scores

print(scores(game1_scores))
