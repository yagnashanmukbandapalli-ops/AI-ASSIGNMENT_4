states = ['WA', 'NT', 'Q', 'SA', 'NSW', 'V', 'T']

available_colors = ['Red', 'Green', 'Blue']

adjacent_states = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'Q': ['NT', 'SA', 'NSW'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

color_domain = {
    state: available_colors.copy()
    for state in states
}

solution = {}

def completed():
    return len(solution) == len(states)

def select_region():
    for state in states:
        if state not in solution:
            return state
    return None

def neighbor_check(state, color):
    for neighbor in adjacent_states[state]:
        if neighbor in solution and solution[neighbor] == color:
            return False
    return True

def valid_choice(state, color):
    return neighbor_check(state, color)

def values_for_state(state):
    return color_domain[state]

def solve_map():
    if completed():
        return True

    current_state = select_region()

    for color in values_for_state(current_state):

        if color not in solution.values():

            if valid_choice(current_state, color):
                solution[current_state] = color

                if solve_map():
                    return True

                solution.pop(current_state)

    return False

answer = solve_map()

if answer:
    print("Solution Found:\n")

    for state in states:
        print(state, "->", solution[state])
else:
    print("No solution exists")
