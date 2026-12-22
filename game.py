
# game.py

# Create an empty 3x3 Tic-Tac-Toe board
def create_board():
    return [" " for _ in range(9)]


# Display the board
def display_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


# Check whether a player has won
def check_winner(board):

    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None


# Check whether the board is full
def is_draw(board):
    return " " not in board

# Get all empty positions on the board
def get_available_moves(board):
    return [i for i in range(9) if board[i] == " "]


# Minimax algorithm
def minimax(board, is_maximizing):

    winner = check_winner(board)

    if winner == "X":
        return 1

    if winner == "O":
        return -1

    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = float("-inf")

        for move in get_available_moves(board):
            board[move] = "X"

            score = minimax(board, False)

            board[move] = " "
            best_score = max(score, best_score)

        return best_score

    else:
        best_score = float("inf")

        for move in get_available_moves(board):
            board[move] = "O"

            score = minimax(board, True)

            board[move] = " "
            best_score = min(score, best_score)

        return best_score


# Find the best move for the AI
def find_best_move(board):

    best_score = float("-inf")
    best_move = None

    for move in get_available_moves(board):
        board[move] = "X"

        score = minimax(board, False)

        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

    return best_move
