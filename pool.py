# POOL TABLE FROM FILE

file = "assign1sample.asm"

POOLTAB = [0]
count = 0

with open(file) as f:
    for line in f:
        line = line.strip()

        if "='" in line:
            count += 1

        if "LTORG" in line or "END" in line:
            POOLTAB.append(count)

print("\nPOOL TABLE")
for i, p in enumerate(POOLTAB):
    print(i, "->", p)