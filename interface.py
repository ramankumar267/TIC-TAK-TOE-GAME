# interface.py (Add this function)

def display_scoreboard(scores):
    print("\n" + "="*20)
    print("      SCOREBOARD")
    print("-" * 20)
    print(f" Player X: {scores['X']} | Player O: {scores['O']} | Ties: {scores['Tie']}")
    print("="*20)

