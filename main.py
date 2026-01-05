
# main.py
from engine import (
    create_board, print_board, check_winner, 
    is_board_full, load_scores, save_score, get_computer_move
)

def play_game():
    board = create_board()
    scores = load_scores()
    
    print("\n--- TIC TAC TOE ---")
    print("1. Player vs Player") 
    print("2. Player vs Computer")
    mode = input("Select mode (1 or 2): ")
    
    current_player = "X"
    
    while True:
        print_board(board)
        
        # Determine if it's the computer's turn
        if mode == "2" and current_player == "O":
            print("Computer is thinking...")
            row, col = get_computer_move(board)
            board[row][col] = "O"
        else:
            # Human turn
            print(f"Player {current_player}'s turn.")
            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter col (0-2): "))
                if board[row][col] == " ":
                    board[row][col] = current_player
                else:
                    print("⚠️ Taken! Try again.")
                    continue
            except (ValueError, IndexError):
                print("❌ Invalid input!")
                continue

        # Check Win/Draw
        if check_winner(board, current_player):
            print_board(board)
            print(f"🎉 {current_player} Wins!")
            save_score(current_player, scores)
            break
        
        if is_board_full(board):
            print_board(board)
            print("🤝 Draw!")
            break

        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    while True:
        play_game()
        if input("\nPlay again? (y/n): ").lower() != 'y':
            break
