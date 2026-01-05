import random

def create_board():
    return [[" " for _ in range(3)] for _ in range(3)]

def print_board(board):
    print("\n")
    for i, row in enumerate(board):
        print(" " + " | ".join(row))
        if i < 2:
            print("---+---+---")
    print("\n")

def check_winner(board, player):
    # Rows & Cols
    for i in range(3):
        if all(board[i][j] == player for j in range(3)) or \
           all(board[j][i] == player for j in range(3)):
            return True
    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] == player != " ":
        return True
    if board[0][2] == board[1][1] == board[2][0] == player != " ":
        return True
    return False

def is_board_full(board):
    return all(cell != " " for row in board for cell in row)

def load_scores():
    try:
        with open("scores.txt", "r") as f:
            data = f.read().split(",")
            return {"X": int(data[0]), "O": int(data[1])}
    except:
        return {"X": 0, "O": 0}

def save_score(winner, scores):
    scores[winner] += 1
    with open("scores.txt", "w") as f:
        f.write(f"{scores['X']},{scores['O']}")
    return scores

def get_computer_move(board):
    empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]
    return random.choice(empty_cells) if empty_cells else None



