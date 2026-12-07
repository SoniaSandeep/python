def is_variable(term):
    return term[0].islower()


def match(pattern, fact, substitution):
    # Predicate names and argument counts must match
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None

    substitution = substitution.copy()

    for p, f in zip(pattern[1:], fact[1:]):
        if is_variable(p):
            if p in substitution:
                if substitution[p] != f:
                    return None
            else:
                substitution[p] = f
        elif p != f:
            return None

    return substitution


def apply_substitution(predicate, substitution):
    return tuple(
        [predicate[0]] +
        [substitution.get(arg, arg) for arg in predicate[1:]]
    )


def find_substitutions(premises, facts, substitution=None):
    if substitution is None:
        substitution = {}

    if not premises:
        return [substitution]

    first = premises[0]
    remaining = premises[1:]
    results = []

    for fact in facts:
        new_substitution = match(first, fact, substitution)

        if new_substitution is not None:
            results.extend(
                find_substitutions(remaining, facts, new_substitution)
            )

    return results


def forward_chaining(facts, rules):
    facts = set(facts)
    changed = True

    while changed:
        changed = False

        for premises, conclusion in rules:
            substitutions = find_substitutions(premises, facts)

            for substitution in substitutions:
                new_fact = apply_substitution(conclusion, substitution)

                if new_fact not in facts:
                    facts.add(new_fact)
                    changed = True
                    print("Derived:", new_fact)

    return facts


# Initial facts
facts = {
    ("Parent", "John", "Mary"),
    ("Parent", "Mary", "Alice")
}

# Rule: If Parent(x, y) and Parent(y, z), then Grandparent(x, z)
rules = [
    (
        [
            ("Parent", "x", "y"),
            ("Parent", "y", "z")
        ],
        ("Grandparent", "x", "z")
    )
]

result = forward_chaining(facts, rules)

print("\nAll facts:")
for fact in sorted(result):
    print(fact)
