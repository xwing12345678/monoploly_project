def has_enough_money(ballance,expense)->bool:
    if not ballance>=expense:
        return False
    return True

def passed_start(player:dict,new_position:int)->bool:
    if not (player['position']<new_position):
        return False
    return True

def passed_start_handler(player:dict,new_position:int)->None:
    if not passed_start(player,new_position):
        return None
    player['ballance'] += 200
    print(f'{player['name']}passed start, collect 200 NIS!')
    return None

def property_unowned(board:list[dict],position:int):
    if not board[position]["owner"] == None:
        return False
    return True

def owned_by_player(player_number:int,property_number:int,board:list[dict]):
    if not property_unowned(board,property_number):
        return False
    if not board[position]["owner"] == property_number:
        return False
    return True

def pay_tax(player:dict,board:list[dict]):
    tax = board[player['position']]['amount']
    player['ballance'] -= tax
    print(f'{player['name']} paid {tax}NIS in taxes.')

def buy_property(player:dict,board:list[dict]):
    price = board[player['position']]['price']
    player['ballance'] -= price
    print(f'{player['name']} bought {board[player['position']]['name']}')
    
def pay_rent(renter:dict,owner:dict,rent:int|float):
    renter['ballance'] -= rent
    owner['ballance'] += rent
    print(f'{renter} paid {owner} {sum} NIS in rent.')

def get_location_by_location_id(id:int,board:list[dict])->dict:
    return board[id]

def handle_landing(player:dict, board:dict[list],player_list:list[dict],new_location_id:int):
    new_location = get_location_by_location_id(new_location_id,board)
    passed_start_handler(player,new_location_id)
    


    
    