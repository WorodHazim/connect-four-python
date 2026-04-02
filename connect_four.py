board = [
    [" ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " "]
]

empty = " "
player_1 = "X"
player_2 = "O"

def print_board(board):
    print()
    for row in board:
        visual_row = []
        for cell in row:
            if cell == "X":
                visual_row.append("🔴")
            elif cell == "O":
                visual_row.append("🟡")
            else:
                visual_row.append("⚪")
        print(" ".join(visual_row))
    print("1  2  3  4  5  6  7")
    print()

def is_valid_column(board, column):
    return board[0][column] == empty

def get_next_open_row(board, column):
    for row in range(5, -1, -1):
        if board[row][column] == empty:
            return row
    return None
        
def drop_piece(board, row, column, piece):
    board[row][column] = piece

def get_player_info(turn):
    if turn % 2 == 0:
        return "Player 1", player_1
    else:
        return "Player 2", player_2

def check_win(board, piece):
    for c in range(4):
        for r in range(6):
            if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:
                return True

    # Check vertical locations for win
    for c in range(7):
        for r in range(3):
            if board[r][c] == piece and board[r+1][c] == piece and board[r+2][c] == piece and board[r+3][c] == piece:
                return True

    # Check positively sloped diagonals
    for c in range(4):
        for r in range(3, 6):
            if board[r][c] == piece and board[r-1][c+1] == piece and board[r-2][c+2] == piece and board[r-3][c+3] == piece:
                return True

    # Check negatively sloped diagonals
    for c in range(4):
        for r in range(3):
            if board[r][c] == piece and board[r+1][c+1] == piece and board[r+2][c+2] == piece and board[r+3][c+3] == piece:
                return True

    return False

def is_draw(board):
    for row in board:
        if empty in row:
            return False
    return True

print_board(board)

for turn in range(42):
    player_name, piece = get_player_info(turn)

    while True:
        try:
            column = int(input(f"{player_name}, choose a column (1-7): ")) - 1
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if column < 0 or column > 6:
            print("Invalid column. Please choose a number between 1 and 7.")
            continue

        if is_valid_column(board, column):
            row = get_next_open_row(board, column)
            drop_piece(board, row, column, piece)
            print_board(board)
            break
        else:
            print("This column is full")
    if check_win(board, piece):
        print(f"{player_name} wins!")
        break
    if is_draw(board):
        print("It's a draw!")
        break
print_board(board)