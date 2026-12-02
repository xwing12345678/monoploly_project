

def get_location_by_location_id(id:int,board:list[dict])->dict:
    return board[id]

def get_player_by_player_number(player_number:int,player_list:list[dict])->dict:
    for player in player_list:
        if player['player_number'] == player_number:
            return player
    raise ValueError('Player does not exists!')