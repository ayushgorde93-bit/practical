# SYMBOL TABLE FROM FILE

file = "assign1sample.asm"

SYMTAB = {}
LC = 0

def get_val(expr):
    if expr.isdigit():
        return int(expr)
    if '+' in expr:
        s, k = expr.split('+')
        return SYMTAB.get(s.strip(), 0) + int(k)
    return SYMTAB.get(expr.strip(), 0)

with open(file) as f:
    for line in f:
        line = line.split(";")[0].strip()
        if not line:
            continue

        parts = line.split()

        if parts[0] == "START":
            LC = int(parts[1])

        elif parts[0] == "ORIGIN":
            LC = get_val(parts[1])

        elif parts[0] in ["LTORG", "END"]:
            continue

        elif len(parts) == 3:   # label present
            label, op, val = parts

            if op == "DC":
                SYMTAB[label] = LC
                LC += 1

            elif op == "DS":
                SYMTAB[label] = LC
                LC += int(val)

            elif op == "EQU":
                SYMTAB[label] = SYMTAB.get(val, 0)

        else:
            LC += 1

print("\nSYMBOL TABLE")
for i, (k, v) in enumerate(SYMTAB.items(), 1):
    print(i, k, v)