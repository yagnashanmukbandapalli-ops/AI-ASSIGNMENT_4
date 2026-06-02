sudoku_board = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]

def display_board(board):
    for row in board:
        for value in row:
            print(value, end=" ")
        print()

def empty_cell(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None

def row_check(board, row, value):
    return value in board[row]

def col_check(board, col, value):
    for row in range(9):
        if board[row][col] == value:
            return True
    return False

def box_check(board, start_row, start_col, value):
    for row in range(start_row, start_row + 3):
        for col in range(start_col, start_col + 3):
            if board[row][col] == value:
                return True
    return False

def valid_number(board, row, col, value):
    box_row = row - row % 3
    box_col = col - col % 3

    return (
        not row_check(board, row, value)
        and not col_check(board, col, value)
        and not box_check(board, box_row, box_col, value)
    )

def solve_board(board):
    location = empty_cell(board)

    if location is None:
        return True

    row, col = location

    for value in range(1, 10):
        if valid_number(board, row, col, value):
            board[row][col] = value

            if solve_board(board):
                return True

            board[row][col] = 0

    return False

print("Input Sudoku:\n")
display_board(sudoku_board)

if solve_board(sudoku_board):
    print("\nSolved Sudoku:\n")
    display_board(sudoku_board)
else:
    print("No solution exists")
