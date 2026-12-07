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


def unify(predicate1, predicate2):
    # Predicates are represented as (name, arguments)
    name1, args1 = predicate1
    name2, args2 = predicate2

    if name1 != name2 or len(args1) != len(args2):
        return None

    substitution = {}

    for x, y in zip(args1, args2):
        substitution = unify_terms(x, y, substitution)

        if substitution is None:
            return None

    return substitution


# Example: Parent(x, John) and Parent(Mary, y)
p1 = ("Parent", ["x", "John"])
p2 = ("Parent", ["Mary", "y"])

result = unify(p1, p2)

if result is None:
    print("Unification failed.")
else:
    print("Unifier:", result)
