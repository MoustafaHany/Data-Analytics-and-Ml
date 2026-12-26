board=[" "]*9
def print_board():
    print(f' {board[0]} | {board[1]} | {board[2]} ')
    print('---+---+---')
    print(f' {board[3]} | {board[4]} | {board[5]} ')
    print('---+---+---')
    print(f' {board[6]} | {board[7]} | {board[8]} ')
    
Player='X'
Moves=0
CountWinX=0
CountWinO=0

def WinnerPlayer(Player):
    return (
        board[0]==board[1]==board[2]==Player or
        board[3]==board[4]==board[5]==Player or
        board[6]==board[7]==board[8]==Player or
        board[0]==board[3]==board[6]==Player or
        board[1]==board[4]==board[7]==Player or
        board[2]==board[5]==board[8]==Player or
        board[0]==board[4]==board[8]==Player or
        board[2]==board[4]==board[6]==Player 
    )

while True:
    print_board()
    try:
        index=int(input(f'Enter Player {Player} The Index Position (1:9) : '))-1
    except:
        print('Please Try To Enter a Number (1:9) !')
        continue
    
    if index>0 and index<=9:
        if board[index]!=" ":
            print('Please Enter Another Position Index This Position is Not Empty')
            continue
    board[index]=Player
    Moves+=1
    if WinnerPlayer(Player):
        print_board()
        print(f'The Winner is Player {Player} ')
        if Player=='X':
            CountWinX+=1
        else:
            CountWinO+=1
        choice=input('Play Again (Y/N) : ').lower()
        if choice=='y':
            board=[" "]*9
            Moves=0
            Player='X'
            continue
        else :
            print('The Count of Win Player X : ',CountWinX)
            print('The Count of Win Player O : ',CountWinO)
            break
    if Moves==9:
        print_board()
        print(f'It is Dray Between Two Players ')
        if Player=='X':
            CountWinX+=1
        else:
            CountWinO+=1
        choice=input('Play Again (Y/N) : ').lower()
        if choice=='y':
            board=[" "]*9
            Moves=0
            Player='X'
            continue
        else :
            print('The Count of Win Player X : ',CountWinX)
            print('The Count of Win Player O : ',CountWinO)
            break
    if Player=='X':
        Player='O'
    else:
        Player='X'
        
            
