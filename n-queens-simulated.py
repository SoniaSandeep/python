import random
import math

N = 8


def heuristic(board):
    # Count pairs of queens attacking each other
    conflicts = 0

    for col1 in range(N):
        for col2 in range(col1 + 1, N):
            if board[col1] == board[col2]:
                conflicts += 1
            elif abs(board[col1] - board[col2]) == abs(col1 - col2):
                conflicts += 1

    return conflicts


def get_neighbor(board):
    neighbor = board[:]

    # Select a random column and move its queen
    col = random.randint(0, N - 1)
    new_row = random.randint(0, N - 1)

    while new_row == neighbor[col]:
        new_row = random.randint(0, N - 1)

    neighbor[col] = new_row
    return neighbor


def simulated_annealing():
    board = [random.randint(0, N - 1) for _ in range(N)]
    temperature = 100.0
    cooling_rate = 0.99
    min_temperature = 0.001

    while temperature > min_temperature:
        current_h = heuristic(board)

        if current_h == 0:
            return board

        neighbor = get_neighbor(board)
        neighbor_h = heuristic(neighbor)

        # Always accept a better state
        if neighbor_h < current_h:
            board = neighbor
        else:
            # Sometimes accept a worse state
            probability = math.exp(
                (current_h - neighbor_h) / temperature
            )

            if random.random() < probability:
                board = neighbor

        # Gradually reduce temperature
        temperature *= cooling_rate

    return board


solution = simulated_annealing()

print("Board:")
for row in range(N):
    line = ""
    for col in range(N):
        if solution[col] == row:
            line += "Q "
        else:
            line += ". "
    print(line)

print("Heuristic value:", heuristic(solution))

if heuristic(solution) == 0:
    print("Solution found!")
else:
    print("No solution found in this run.")
