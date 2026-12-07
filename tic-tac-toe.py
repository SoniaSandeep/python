def print_board(board):
    for r in range(3):
        print(" | ".join(board[r * 3:(r + 1) * 3]))
        if r < 2:
            print("--+---+--")


def winner(board):
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] and board[a] in ("X", "O"):
            return board[a]

    return None


def play():
    board = [str(i + 1) for i in range(9)]
    player = "X"

    while True:
        print_board(board)

        try:
            move = int(input(f"Player {player}, choose cell 1-9: ")) - 1
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue

        if move not in range(9) or board[move] in ("X", "O"):
            print("Invalid or occupied cell.")
            continue

        board[move] = player

        if winner(board):
            print_board(board)
            print(f"Player {player} wins!")
            break

        if all(cell in ("X", "O") for cell in board):
            print_board(board)
            print("It's a draw!")
            break

        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    play()
