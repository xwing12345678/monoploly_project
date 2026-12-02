from random import randint
from money_and_property_logic import handle_landing
def prompt_enter(player):
    print(f"{player['name']}'s turn | Balance: {player['ballance']} NIS")
    catch = input('Press Enter to roll')

def roll_dice()->list[int]:
    die1 = randint(1,6)
    die2 = randint(1,6)
    total = die1+die2
    return [die1,die2,total]

def get_new_position(player_position:int,roll:int)->int:
    position_total = player_position+roll
    if position_total>=24:
        position_total -=24
    new_position = position_total
    return new_position

def display_balances(player_list:list[dict]):
    balances = f'Balances: '
    for player in player_list:
        ballance = player['ballance']
        name = player['name']
        balances += f'{name} {ballance} NIS |' 
    print(balances)
    print("")
    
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

def play_turn(current_player:dict,board:list[dict],player_list:list[dict]):
    prompt_enter(current_player)
    rolls = roll_dice()
    die1,die2,total = rolls[0],rolls[1],rolls[2]
    player_position = current_player['position']
    new_position = get_new_position(player_position,total)
    print(f'Dice: {die1} + {die2} = {total} | Landed on: {board[new_position]['name']}')
    handle_landing(current_player,board,player_list,new_position)
    display_balances(player_list)
    return None






