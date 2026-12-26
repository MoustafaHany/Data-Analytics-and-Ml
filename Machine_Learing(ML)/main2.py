Board=[" "," "," ",
       " "," "," ",
       " "," "," "]
def Print_Board():
    print(f" {Board[0]} | {Board[1]} | {Board[2]} ")
    print('---+---+---')
    print(f" {Board[3]} | {Board[4]} | {Board[5]} ")
    print('---+---+---')
    print(f" {Board[6]} | {Board[7]} | {Board[8]} ")
    print('---+---+---')

Player='X'
Moves=0

def Check_Winner(Player):
    if (Board[0]==Board[1]==Board[2]==Player or
        Board[3]==Board[4]==Board[5]==Player or
        Board[6]==Board[7]==Board[8]==Player or
        Board[0]==Board[3]==Board[6]==Player or
        Board[1]==Board[4]==Board[7]==Player or
        Board[2]==Board[5]==Board[8]==Player or
        Board[0]==Board[4]==Board[8]==Player or
        Board[2]==Board[4]==Board[6]==Player 
        ):
        return True
    return False

while True:
    Print_Board()
    pos=int(input('Enter Your Position (1:9) : '))-1
    if Board[pos]==" ":
        Board[pos]=Player
        Moves+=1
    else :
        print('Please Try Again This Position is Not Empty !')
        continue
    if Check_Winner(Player):
        Print_Board()
        print(f'The Player {Player} is Win ')
        break
    if Moves==9:
        Print_Board()
        print('It is Draw !')
        break
    if Player=='X':
        Player='O'
    else:
        Player='X'
        
        
    
    