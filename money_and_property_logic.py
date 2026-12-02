from validations import in_valid_choices
from get_dict_by_id import get_location_by_location_id,get_player_by_player_number

def move_player(player:dict,new_position:int):
    player['position'] = new_position

def has_enough_money(ballance,expense)->bool:
    if not ballance>=expense:
        return False
    return True

def passed_start(player:dict,new_position:int)->bool:
    if not (player['position']>new_position):
        return False
    return True

def passed_start_handler(player:dict,new_position:int)->None:
    if not passed_start(player,new_position):
        return None
    player['ballance'] += 200
    print(f'{player['name']} passed start, collect 200 NIS!')
    return None

def property_unowned(board:list[dict],position:int):
    if not board[position]["owner"] == None:
        return False
    return True

def owned_by_player(player_number:int,property_number:int,board:list[dict]):
    if property_unowned(board,property_number):
        return False
    if not board[property_number]["owner"] == player_number:
        return False
    return True

def pay_tax(player:dict,board:list[dict]):
    tax = board[player['position']]['amount']
    player['ballance'] -= tax
    print(f'{player['name']} paid {tax}NIS in taxes.')

def buy_property_handler(player:dict,board:list[dict]):
    property_dict = board[player['position']]
    price = property_dict['price']
    if not has_enough_money(player['ballance'],price):
        return None
    
    choice = ''
    valid_choices = ['y','n']
    property_name = property_dict['name']
    while not in_valid_choices(choice,valid_choices):
        choice = input(f'Buy {property_name} {price} NIS? [y/n]: ')
    
    if choice == 'y':
        player['ballance'] -= price
        property_dict['owner'] = player['player_number']
        print(f'{player['name']} bought {property_name}')
    
def pay_rent(renter:dict,owner:dict,rent:int|float):
    renter['ballance'] -= rent
    owner['ballance'] += rent
    print(f'{renter['name']} paid {owner['name']} {rent} NIS in rent.')

def bankrupt_player(bankrupt_player:dict,player_list:list[dict]):
    for player_id,player in enumerate(player_list):
        if player['player_number'] == bankrupt_player['player_number']:
            player_list.pop(player_id)
            break
    return bankrupt_player

def handle_landing(player:dict, board:dict[list],player_list:list[dict],new_location_id:int):
    new_location = get_location_by_location_id(new_location_id,board)
    new_location_type = new_location["type"]
    passed_start_handler(player,new_location_id)
    move_player(player,new_location_id)
    player_number = player['player_number']
    if new_location_type == 'parking':
        return None
    if new_location_type == 'tax':
        if not has_enough_money(player['ballance'],board[new_location_id]['amount']):
            bankrupt_player(player,player_list)
        pay_tax(player,board)
        return None
    if new_location_type == 'property':
        if property_unowned(board,new_location_id):
            buy_property_handler(player,board)
            return None
        if owned_by_player(player_number,new_location_id,board):
            return None
        rent = new_location['rent']
        property_owner_number = new_location['owner']
        owner = get_player_by_player_number(property_owner_number,player_list)
        if not has_enough_money(player['ballance'],rent):
            bankrupt_player(player,player_list)
            return None
        pay_rent(player,owner,rent)
        return None
    
    return None







    
    