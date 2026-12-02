from board import board
from setup import create_player
from turn import play_turn,switch_player

def play_game(board:list[dict]):
    player1 = create_player(1)
    player2 = create_player(2)
    player_list = [player1,player2]
    current_player = player_list[0]
    print('=== Monopoly ===')
    while len(player_list)>1:
        play_turn(current_player,board,player_list)
        if len(player_list)<=1:
            print(f'{player_list[0]['name']} won!' )
            break
        current_player = switch_player(player_list,current_player)


