import random

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

def check_winner(board, player):
    win_states = [
        # rows
        [board[0], board, board],
        [board, board, board],
        [board, board, board],
        # columns
        [board, board, board],
        [board, board, board],
        [board, board, board],
        # diagonals
        [board, board, board],
        [board, board, board],
    ]
    return [player, player, player] in win_states

def get_empty_cells(board):
    return [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]

def tic_tac_toe():
    board = [[" "] * 3 for _ in range(3)]
    user = input("Choose your symbol (X or O): ").upper()
    while user not in ["X", "O"]:
        user = input("Invalid choice. Choose X or O: ").upper()
    comp = "O" if user == "X" else "X"

    print("\nGame Start! You play first.")
    print_board(board)

    for turn in range(9):
        if turn % 2 == 0:  # User move
            while True:
                try:
                    r, c = map(int, input("Enter row and col (0-2 0-2): ").split())
                    if (r, c) in get_empty_cells(board):
                        board[r][c] = user
                        break
                    else:
                        print("Invalid/occupied cell, try again.")
                except:
                    print("Enter numbers like: 1 2")
        else:  # Computer move
            r, c = random.choice(get_empty_cells(board))
            board[r][c] = comp
            print("Computer's move:")

        print_board(board)

        if check_winner(board, user):
            print("🎉 You win!")
            return
        if check_winner(board, comp):
            print("😞 Computer wins!")
            return

    print("It's a draw!")

# Run game
tic_tac_toe()
