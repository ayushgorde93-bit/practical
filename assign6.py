def optimize_TAC(tac):
    constants = {}
    optimized_code = []

    for line in tac:
        line = line.strip()

        # Ignore 'end' or empty lines
        if line.lower() == "end" or line == "":
            continue

        if "=" not in line:
            optimized_code.append(line)
            continue

        left, right = map(str.strip, line.split("="))

        # Replace known constants in RHS
        for var in constants:
            right = right.replace(var, str(constants[var]))

        # Algebraic Simplification
        if "+ 0" in right:
            right = right.replace("+ 0", "")
        if "* 1" in right:
            right = right.replace("* 1", "")

        # Constant Folding
        try:
            value = eval(right)
            constants[left] = value
            optimized_code.append(f"{left} = {value}")
        except:
            optimized_code.append(f"{left} = {right}")

    return optimized_code


# 🔹 Input from user
print("Enter TAC statements (type 'end' to stop):")
tac = []

while True:
    line = input()
    tac.append(line)
    if line.strip().lower() == "end":
        break

# 🔹 Optimization
result = optimize_TAC(tac)

# 🔹 Output
print("\nOptimized Three Address Code:")
for line in result:
    print(line)