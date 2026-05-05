'''Q. Write a program to generate three address code for the simple expression.

Enter expression/assignment/if (or 'exit'): a = b + c * d

Enter expression: if (a+b)
Enter statement inside if: x = y+z
'''


# three_address_code.py

temp_count = 1  # Counter for temporary variables

def new_temp():
    """Generate a new temporary variable"""
    global temp_count
    t = f"t{temp_count}"
    temp_count += 1
    return t

def generate_TAC(expr):
    """Recursively generate TAC for an expression"""
    expr = expr.replace(" ", "")  # remove spaces

    # Handle parentheses
    if expr.startswith("(") and expr.endswith(")"):
        return generate_TAC(expr[1:-1])

    # Handle binary + and -
    paren = 0
    for i in range(len(expr)-1, -1, -1):
        if expr[i] == ')':
            paren += 1
        elif expr[i] == '(':
            paren -= 1
        elif paren == 0 and expr[i] in '+-':
            left = expr[:i]
            right = expr[i+1:]
            t1 = generate_TAC(left)
            t2 = generate_TAC(right)
            t = new_temp()
            print(f"{t} = {t1} {expr[i]} {t2}")
            return t

    # Handle * and /
    paren = 0
    for i in range(len(expr)-1, -1, -1):
        if expr[i] == ')':
            paren += 1
        elif expr[i] == '(':
            paren -= 1
        elif paren == 0 and expr[i] in '*/':
            left = expr[:i]
            right = expr[i+1:]
            t1 = generate_TAC(left)
            t2 = generate_TAC(right)
            t = new_temp()
            print(f"{t} = {t1} {expr[i]} {t2}")
            return t

    # Unary minus
    if expr.startswith('-'):
        t = new_temp()
        val = generate_TAC(expr[1:])
        print(f"{t} = -{val}")
        return t

    # Base case: variable or constant
    return expr

def handle_assignment(line):
    """Handle simple assignment"""
    if '=' in line:
        left, right = line.split('=', 1)
        left = left.strip()
        right = right.strip()
        t = generate_TAC(right)
        print(f"{left} = {t}")

def handle_if(line, stmt):
    """Handle simple if statements"""
    cond = line[line.find("(")+1:line.find(")")]
    t_cond = generate_TAC(cond)
    t_stmt = generate_TAC(stmt)
    print(f"t1 = {t_cond}")
    print(f"if t1 goto L1")
    print(f"goto L2")
    print(f"L1: {stmt} = {t_stmt}")
    print(f"L2:")

if __name__ == "__main__":
    while True:
        line = input("Enter expression/assignment/if (or 'exit'): ").strip()
        if line.lower() == 'exit':
            break
        if line.startswith("if"):
            stmt = input("Enter statement inside if: ").strip()
            handle_if(line, stmt)
        else:
            handle_assignment(line)
            
            
            
            