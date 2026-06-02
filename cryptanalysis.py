characters = ['S', 'E', 'N', 'D', 'M', 'O', 'R', 'Y']

digit_domain = {
    ch: list(range(10))
    for ch in characters
}

solution = {}

def unique_digits():
    assigned_digits = list(solution.values())
    return len(assigned_digits) == len(set(assigned_digits))

def first_digit_check():
    return not (
        solution.get('S') == 0 or
        solution.get('M') == 0
    )

def column_check():
    if all(ch in solution for ch in ['D', 'E', 'Y']):
        if (solution['D'] + solution['E']) % 10 != solution['Y']:
            return False

    if all(ch in solution for ch in ['N', 'R', 'E']):
        if (solution['N'] + solution['R']) % 10 != solution['E']:
            return False

    if all(ch in solution for ch in ['E', 'O', 'N']):
        if (solution['E'] + solution['O']) % 10 != solution['N']:
            return False

    if all(ch in solution for ch in ['S', 'M', 'O']):
        if (solution['S'] + solution['M']) % 10 != solution['O']:
            return False

    return True

def check_complete_sum():
    if len(solution) != len(characters):
        return True

    s = solution['S']
    e = solution['E']
    n = solution['N']
    d = solution['D']
    m = solution['M']
    o = solution['O']
    r = solution['R']
    y = solution['Y']

    send_num = 1000 * s + 100 * e + 10 * n + d
    more_num = 1000 * m + 100 * o + 10 * r + e
    money_num = 10000 * m + 1000 * o + 100 * n + 10 * e + y

    return send_num + more_num == money_num

def valid_assignment():
    return (
        unique_digits()
        and first_digit_check()
        and column_check()
        and check_complete_sum()
    )

def next_letter():
    for ch in characters:
        if ch not in solution:
            return ch
    return None

def solve_puzzle():
    if len(solution) == len(characters):
        return check_complete_sum()

    current = next_letter()

    for digit in digit_domain[current]:
        if digit not in solution.values():
            solution[current] = digit

            if valid_assignment():
                if solve_puzzle():
                    return True

            solution.pop(current)

    return False

answer = solve_puzzle()

if answer:
    print("Solution Found:\n")

    for letter in sorted(solution):
        print(letter, "=", solution[letter])

    s = solution['S']
    e = solution['E']
    n = solution['N']
    d = solution['D']
    m = solution['M']
    o = solution['O']
    r = solution['R']
    y = solution['Y']

    send_num = 1000 * s + 100 * e + 10 * n + d
    more_num = 1000 * m + 100 * o + 10 * r + e
    money_num = 10000 * m + 1000 * o + 100 * n + 10 * e + y

    print("\nVerification:")
    print(send_num, "+", more_num, "=", money_num)

else:
    print("No solution exists")
