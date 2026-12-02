from random import randint

def prompt_enter(player):
    print(f"{player['name']}'s turn | Balance: {player['ballance']} NIS")
    catch = input('Press Enter to roll')

def roll_dice(board)->int:
    die1 = randint(1,6)
    die2 = randint(1,6)
    total = die1+die2
    print(f'Dice: {die1} + {die2} = {total} | Landed on: {board["name"]}')
    return total

def get_new_position(player_position:int,roll:int):
    position_total = player_position+roll
    if position_total>24:
        position_total -=24
    return new_position

def move_player(player:dict,new_position:int):
    player['position'] = new_position

def display_balances(player1, player2):
    print(f'Balances: {player1['name']} {player1['ballance']} NIS | {player1['name']} {player1['ballance']} NIS')
    
def switch_player(player_list:list,current_player:dict)->current_player:
    player_count = len(player_list)
    current_player_number = current_player['player_number']
    if current_player_number == player_count:
        new_current_player = player_list[0]
        return new_current_player
    for index,player in enumerate(player_list):
        if player['player_number'] == current_player_number:
            new_current_player = player_list[index+1]
            break
    return new_current_player

def bankrupt_player(bankrupt_player:dict,player_list:list[dict]):
    for player in player_list:
        if player['player_number'] == bankrupt_player['player_number']:
            player_list.pop(player)
            break
    return bankrupt_player





