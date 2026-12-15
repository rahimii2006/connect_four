def creat_board():
    """
    Creat and return an empty 6*7 game board
    """
    board=[]
    for i in range (6):
        row=[]
        for j in range (7):
            row.append(" ")

        board.append(row)

    return board

def showing_board(board):
    """
    Display the game board.
    """
    for row in board:
        for cell in row:
            print(cell , end="|")

        print()


def drop_piece(board,j,piece):
    """
    Drop player's piece into the selected column.
    """
    for row in range (5,-1,-1):
        if board[row][j]== ' ':
            board[row][j]=piece
            return True

    return False


def check_right_to_left(board):
    """
    check for four matching pieces in right to left row.
    """
    for row in range(6):
        for j in range(4):
            if (board[row][j]!=" " and board[row][j]== board[row][j+1] == board[row][j+2] == board[row][j+3]):
                return True

    return False

def check_up_to_down(board):
    """
    check for four matching pieces in check_up_to_down column .
    """
    for row in range(3):
            for j in range(7):
                if (board[row][j]!=" " and board[row][j] == board[row+1][j] == board[row+2][j] == board[row+3][j]):
                    return True

    return False

def check_diagonal_right(board):
    """
    Check for four matching pieces in right diagonal.
    """
    for row in range(3):
        for j in range (4):
            if (board[row][j]!=" "
                 and board[row][j]
                 == board[row+1][j+1]
                 == board[row+2][j+2] 
                 == board[row+3][j+3]):
                return True
            
    return False


def check_diagonal_left(board):
    """
    Check for four matching pieces in left diagonal.

    """
    for row in range(3):
        for j in range (3,7):
            if (board[row][j]!=" " and 
                board[row][j] == 
                board[row+1][j-1] == 
                board[row+2][j-2] == 
                board[row+3][j-3]):
                return True
            
    return False


def check_who_wins(board):
    """
    check who wins in this game.
    """
    if (check_right_to_left(board) or 
        check_up_to_down(board) or 
        check_diagonal_right(board) or 
        check_diagonal_left(board)):
        return True

    return False

def check_cells(board):
    """
    Check the board game is full or no.
    """
    for j in board[0]:
        if j ==" ":
            return False
    return True            




board=creat_board()

player="X"
while True:
    showing_board(board)

    print(f"Whos Turn:{player}")
    j=int(input("Enter column (0-6):"))
    if j < 0 or j > 6 :
        print("Invalid input!Choose number between 0 and 6 .")
        continue
    success=drop_piece(board,j,player)

    while not success:
        print("This column is full")
        j=int(input("Enter column (0-6):"))
        
        success=drop_piece(board,j,player)

    if check_who_wins(board):
        showing_board(board)
        print(f"Player : {player} , wins!")
        break

    elif check_cells(board):
        showing_board(board)
        print("No winner")
        break

    if player=="X":
        player="O"
    else:
        player="X"

