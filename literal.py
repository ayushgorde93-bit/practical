# LITERAL TABLE FROM FILE

file = "assign1sample.asm"

LITTAB = []
LC = 0
start = 0

with open(file) as f:
    lines = f.readlines()

for line in lines:
    line = line.split(";")[0].strip()
    if not line:
        continue

    parts = line.split()

    if parts[0] == "START":
        LC = int(parts[1])

    elif parts[0] == "ORIGIN":
        if '+' in parts[1]:
            base, offset = parts[1].split('+')
            LC = int(offset)  # simplified
        else:
            LC = int(parts[1])

    elif parts[0] == "LTORG":
        for i in range(start, len(LITTAB)):
            lit, _ = LITTAB[i]
            LITTAB[i] = (lit, LC)
            LC += 1
        start = len(LITTAB)

    elif parts[0] == "END":
        for i in range(start, len(LITTAB)):
            lit, _ = LITTAB[i]
            LITTAB[i] = (lit, LC)
            LC += 1

    else:
        if "='" in line:
            lit = line.split("=")[1]
            LITTAB.append((lit, -1))
        LC += 1

print("\nLITERAL TABLE")
for i, (lit, addr) in enumerate(LITTAB, 1):
    print(i, lit, addr)