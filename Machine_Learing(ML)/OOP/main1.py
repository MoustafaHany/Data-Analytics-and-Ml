board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

def print_board():
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    
def check_winner(player):
    if ((board[0]==board[1]==board[2]) or 
        (board[3]==board[4]==board[5]) or
        (board[6]==board[7]==board[8]) or
        (board[0]==board[3]==board[6]) or
        (board[1]==board[4]==board[7]) or
        (board[2]==board[5]==board[8]) or
        (board[0]==board[4]==board[8]) or 
        (board[2]==board[4]==board[6])):
        return True
    return False
player='X'
moves =0

while True:
   print_board()
   position=int(input('Enter The Number of Position (1-9) :'))-1
   if board[position]==" ":
       board[position]=player
       moves=moves+1
   else :
       print('This Position Not Allow to Add X or O ')
       continue
   if  check_winner(player):
       print_board()
       print(f'The Player {player} is Win !')
       break
   
   if moves==9:
       print_board()
       print(f'The The Game is Draw Between Players !')
       break
   
   if player=='X':
       player=='O'
   else:
       player=='X'
       
       
       
    
    
    

