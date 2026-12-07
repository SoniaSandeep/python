# Alpha-Beta Pruning

def alpha_beta(node, depth, alpha, beta, maximizing_player):
    # If leaf node is reached, return its value
    if depth == 0 or isinstance(node, int):
        return node

    if maximizing_player:
        max_value = float("-inf")

        for child in node:
            value = alpha_beta(child, depth - 1, alpha, beta, False)
            max_value = max(max_value, value)
            alpha = max(alpha, max_value)

            # Prune remaining branches
            if beta <= alpha:
                break

        return max_value

    else:
        min_value = float("inf")

        for child in node:
            value = alpha_beta(child, depth - 1, alpha, beta, True)
            min_value = min(min_value, value)
            beta = min(beta, min_value)

            # Prune remaining branches
            if beta <= alpha:
                break

        return min_value


# Example game tree:
# Root is MAX, next level is MIN, leaves are utility values
tree = [
    [3, 5],
    [6, 9]
]

result = alpha_beta(
    tree,
    depth=2,
    alpha=float("-inf"),
    beta=float("inf"),
    maximizing_player=True
)

print("Best value:", result)
