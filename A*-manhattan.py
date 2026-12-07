import heapq

START = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def get_successors(state):
    successors = []
    blank = state.index(0)
    row, col = divmod(blank, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col
            new_state = list(state)

            new_state[blank], new_state[new_blank] = (
                new_state[new_blank], new_state[blank]
            )

            successors.append(tuple(new_state))

    return successors


def heuristic(state, goal):
    distance = 0

    for i in range(9):
        tile = state[i]

        if tile != 0:
            current_row, current_col = divmod(i, 3)
            goal_index = goal.index(tile)
            goal_row, goal_col = divmod(goal_index, 3)

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


def astar(start, goal):
    # Priority queue stores: (f, g, state, path)
    pq = [(heuristic(start, goal), 0, start, [start])]
    best_g = {start: 0}

    while pq:
        f, g, state, path = heapq.heappop(pq)

        if state == goal:
            return path

        if g > best_g[state]:
            continue

        for next_state in get_successors(state):
            new_g = g + 1

            if next_state not in best_g or new_g < best_g[next_state]:
                best_g[next_state] = new_g
                h = heuristic(next_state, goal)
                new_f = new_g + h

                heapq.heappush(
                    pq, (new_f, new_g, next_state, path + [next_state])
                )

    return None


def print_solution(path):
    if path is None:
        print("No solution found.")
        return

    print("Moves:", len(path) - 1)

    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i + 3])
        print()


path = astar(START, GOAL)
print_solution(path)
