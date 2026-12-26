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
    if (board[0] == board[1] == board[2] == player or
        board[3] == board[4] == board[5] == player or
        board[6] == board[7] == board[8] == player or
        board[0] == board[3] == board[6] == player or
        board[1] == board[4] == board[7] == player or 
        board[2] == board[5] == board[8] == player or
        board[0] == board[4] == board[8] == player or
        board[2] == board[4] == board[6] == player):
        return True
    return False

player = "X"
moves = 0

while True:
    print_board()
    pos = int(input(f"Player {player}, enter position (1-9): ")) - 1

    if board[pos] ==" ":
        board[pos] = player
        moves += 1
        
    else:
        print("This position is already taken")
        continue

    if check_winner(player):
        print_board()
        print(f"Player {player} wins!")
        break
    
    if moves == 9:
        print_board()
        print("It's a draw!")
        break

    player = "O" if player == "X" else "X"
