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
    

    



