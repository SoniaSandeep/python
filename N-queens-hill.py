import random

N = 8


def heuristic(board):
    # Count pairs of queens attacking each other
    conflicts = 0

    for col1 in range(N):
        for col2 in range(col1 + 1, N):
            # Same row or same diagonal
            if board[col1] == board[col2]:
                conflicts += 1
            elif abs(board[col1] - board[col2]) == abs(col1 - col2):
                conflicts += 1

    return conflicts


def get_best_neighbor(board):
    best_board = board[:]
    best_h = heuristic(board)

    for col in range(N):
        original_row = board[col]

        for row in range(N):
            if row == original_row:
                continue

            neighbor = board[:]
            neighbor[col] = row

            h = heuristic(neighbor)

            if h < best_h:
                best_h = h
                best_board = neighbor

    return best_board, best_h


def hill_climbing():
    while True:
        # Randomly place one queen in each column
        board = [random.randint(0, N - 1) for _ in range(N)]

        while True:
            current_h = heuristic(board)

            if current_h == 0:
                return board

            neighbor, neighbor_h = get_best_neighbor(board)

            # Local optimum: restart with a new random board
            if neighbor_h >= current_h:
                break

            board = neighbor


solution = hill_climbing()

print("Solution:")
for row in range(N):
    line = ""
    for col in range(N):
        if solution[col] == row:
            line += "Q "
        else:
            line += ". "
    print(line)

print("Heuristic value:", heuristic(solution))
