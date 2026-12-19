import pandas as pd

def check_win(player):
    if (df_board.iat[0,0] == player
        and df_board.iat[1,0] == player
        and df_board.iat[2,0] == player
    ):
        return True
    elif (df_board.iat[0,1] == player
        and df_board.iat[1,1] == player
        and df_board.iat[2,1] == player
    ):
        return True
    elif (df_board.iat[0,2] == player + "|"
        and df_board.iat[1,2] == player + "|"
        and df_board.iat[2,2] == player + "|"
    ):
        return True
    elif (df_board.iat[0,0] == player
        and df_board.iat[0,1] == player
        and df_board.iat[0,2] == player + "|"
    ):
        return True
    elif (df_board.iat[1,0] == player
        and df_board.iat[1,1] == player
        and df_board.iat[1,2] == player + "|"
    ):
        return True
    elif (df_board.iat[2,0] == player
        and df_board.iat[2,1] == player
        and df_board.iat[2,2] == player + "|"
    ):
        return True
    elif (df_board.iat[0,0] == player
        and df_board.iat[1,1] == player
        and df_board.iat[2,2] == player + "|"
    ):
        return True
    elif (df_board.iat[0,2] == player + "|"
        and df_board.iat[1,1] == player
        and df_board.iat[2,0] == player
    ):
        return True
    else:
        return False

df_board = pd.DataFrame(index=range(3), columns=range(3))
df_board.at[0,0]='|_'
df_board.at[0,1]='|_'
df_board.at[0,2]='|_|'
df_board.at[1,0]='|_'
df_board.at[1,1]='|_'
df_board.at[1,2]='|_|'
df_board.at[2,0]='| '
df_board.at[2,1]='| '
df_board.at[2,2]='| |'
counter=0
game_on=True
user=1
while game_on:
    move = input('Enter position row-column:')
    row = int(move.split('-')[0])
    column = int(move.split('-')[1])
    if row >3 or row <1 or column >3 or column < 1:
        print('Must be value between 1 and 3')
        continue
    if df_board.at[row-1,column-1] == '|x' or df_board.at[row-1,column-1] == '|o':
        print('Pick an empty cell')
        continue
    if user == 1:
        df_board.at[row-1,column-1] = '|x'
        user = 0
    else:
        df_board.at[row-1, column-1] = '|o'
        user = 1
    print(df_board)
    counter += 1
    if check_win('|x'):
        print('x wins')
    elif check_win('|o'):
        print('o wins')
    if counter==9:
        print('draw')
    play_again = input("play again? y/n ")
    if play_again == 'y':
        continue
    else:
        game_on = False



