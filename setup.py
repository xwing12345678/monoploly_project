from validations import is_non_empty_string,is_identical_player
from board import board

def create_player(player_number:int)->dict:
    name = ""
    starting_ballance = 1500
    valid_name = False
    while valid_name == False:
        name = input('Enter the new player name: ')
        if not is_non_empty_string(name):
            print('Error, name cannot be empty!')
            continue
        return {'name':name,'ballance':starting_ballance,'player_number':player_number,'position':0}







    
