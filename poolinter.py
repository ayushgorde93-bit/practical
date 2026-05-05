# POOL TABLE + INTERMEDIATE CODE

file = "assign1sample.asm"

LC = 0
LITTAB = []
POOLTAB = [0]
IC = []

def process_literals():
    global LC
    start = POOLTAB[-1]

    for i in range(start, len(LITTAB)):
        lit, addr = LITTAB[i]
        if addr == -1:
            LITTAB[i] = (lit, LC)
            IC.append(f'{LC} (DL,01) (C,{lit.strip("=\'")})')
            LC += 1

    POOLTAB.append(len(LITTAB))


with open(file) as f:
    for line in f:
        line = line.split(";")[0].strip()
        if not line:
            continue

        parts = line.split()

        # START
        if parts[0] == "START":
            LC = int(parts[1])
            IC.append(f'(AD,01) (C,{LC})')

        # ORIGIN
        elif parts[0] == "ORIGIN":
            if '+' in parts[1]:
                base, offset = parts[1].split('+')
                LC = int(offset) + LC   # simplified
            else:
                LC = int(parts[1])
            IC.append(f'(AD,03)')

        # LTORG
        elif parts[0] == "LTORG":
            IC.append("(AD,04)")
            process_literals()

        # END
        elif parts[0] == "END":
            process_literals()
            IC.append("(AD,02)")

        # DC
        elif "DC" in parts:
            value = parts[-1]
            IC.append(f'{LC} (DL,01) (C,{value})')
            LC += 1

        # DS
        elif "DS" in parts:
            size = int(parts[-1])
            IC.append(f'{LC} (DL,02) (C,{size})')
            LC += size

        # EQU (ignore for IC)
        elif "EQU" in parts:
            IC.append(f'(AD,05)')

        # Instructions
        else:
            if "='" in line:
                lit = line.split("=")[1]
                LITTAB.append((lit, -1))
                IC.append(f'{LC} (IS) (L,{len(LITTAB)})')
            else:
                IC.append(f'{LC} (IS)')

            LC += 1


# -------- OUTPUT --------

print("\nINTERMEDIATE CODE")
for line in IC:
    print(line)

print("\nPOOL TABLE")
for i, p in enumerate(POOLTAB):
    print(i, "->", p)