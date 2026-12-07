def simple_reflex_agent(location, status):
    # Uses only the current location and room status.
    if status == "Dirty":
        return "Suck"

    if location == "A":
        return "Right"
    else:
        return "Left"


def run_simple_reflex(state, location="A", steps=10):
    for step in range(steps):
        status = state[location]
        action = simple_reflex_agent(location, status)

        print(
            f"Step {step + 1}: "
            f"Location={location}, Status={status}, Action={action}"
        )

        if action == "Suck":
            state[location] = "Clean"
        elif action == "Right":
            location = "B"
        elif action == "Left":
            location = "A"


def goal_based_agent(state, location):
    # Stops when both rooms are clean.
    if all(status == "Clean" for status in state.values()):
        return "Stop"

    if state[location] == "Dirty":
        return "Suck"

    if location == "A":
        return "Right"
    else:
        return "Left"


def run_goal_based(state, location="A"):
    while True:
        action = goal_based_agent(state, location)
        print(f"Location={location}, Action={action}")

        if action == "Stop":
            break
        elif action == "Suck":
            state[location] = "Clean"
        elif action == "Right":
            location = "B"
        elif action == "Left":
            location = "A"


if __name__ == "__main__":
    initial_state = {"A": "Dirty", "B": "Dirty"}

    print("Simple Reflex Agent:")
    run_simple_reflex(initial_state.copy())

    print("\nGoal-Based Agent:")
    run_goal_based(initial_state.copy())
