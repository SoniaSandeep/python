from itertools import product


def evaluate(expression, values):
    # Evaluate a propositional expression using its truth assignment
    return eval(expression, {}, values)


def entails(kb, query, symbols):
    # Generate all possible truth assignments
    for truth_values in product([False, True], repeat=len(symbols)):
        values = dict(zip(symbols, truth_values))

        # Check whether every sentence in the KB is true
        if all(evaluate(sentence, values) for sentence in kb):
            # If KB is true but query is false, entailment fails
            if not evaluate(query, values):
                return False

    return True


# Symbols are represented as Python variables
symbols = ["P", "Q"]

# Knowledge Base: P implies Q, and P is true
kb = [
    "not P or Q",
    "P"
]

query = "Q"

if entails(kb, query, symbols):
    print("KB entails the query.")
else:
    print("KB does not entail the query.")
