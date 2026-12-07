# Literal format: (is_negated, predicate, arguments)
# Example: (False, "Human", ["Socrates"])
#          (True,  "Human", ["x"])


def is_variable(term):
    return term[0].islower()


def apply_substitution(term, substitution):
    while term in substitution:
        term = substitution[term]
    return term


def unify_terms(x, y, substitution):
    x = apply_substitution(x, substitution)
    y = apply_substitution(y, substitution)

    if x == y:
        return substitution

    if is_variable(x):
        substitution[x] = y
        return substitution

    if is_variable(y):
        substitution[y] = x
        return substitution

    return None


def unify_arguments(args1, args2):
    if len(args1) != len(args2):
        return None

    substitution = {}

    for x, y in zip(args1, args2):
        substitution = unify_terms(x, y, substitution)

        if substitution is None:
            return None

    return substitution


def apply_to_literal(literal, substitution):
    negated, predicate, arguments = literal

    new_arguments = [
        apply_substitution(arg, substitution)
        for arg in arguments
    ]

    return (negated, predicate, new_arguments)


def resolve(clause1, clause2):
    # Try each pair of literals in the two clauses
    for i, literal1 in enumerate(clause1):
        for j, literal2 in enumerate(clause2):

            # They must have the same predicate and opposite signs
            if (literal1[0] != literal2[0] and
                    literal1[1] == literal2[1]):

                substitution = unify_arguments(
                    literal1[2], literal2[2]
                )

                if substitution is not None:
                    # Remove the complementary literals
                    remaining = (
                        clause1[:i] + clause1[i + 1:] +
                        clause2[:j] + clause2[j + 1:]
                    )

                    # Apply substitutions to the remaining literals
                    resolvent = [
                        apply_to_literal(lit, substitution)
                        for lit in remaining
                    ]

                    return resolvent

    return None


# Knowledge Base:
# 1. All humans are mortal: NOT Human(x) OR Mortal(x)
# 2. Socrates is human: Human(Socrates)

clause1 = [
    (True, "Human", ["x"]),
    (False, "Mortal", ["x"])
]

clause2 = [
    (False, "Human", ["Socrates"])
]

# Negation of the query: NOT Mortal(Socrates)
query_negation = [
    (True, "Mortal", ["Socrates"])
]


# Resolve clause1 with clause2
result1 = resolve(clause1, clause2)
print("First resolvent:", result1)

# Resolve the result with the negated query
result2 = resolve(result1, query_negation)
print("Second resolvent:", result2)

if result2 == []:
    print("Empty clause derived. Query is proved.")
else:
    print("Could not prove the query.")
