# SIMPLE INTERMEDIATE CODE

file = "assign1sample.asm"

LC = 0

with open(file) as f:
    for line in f:
        line = line.split(";")[0].strip()
        if not line:
            continue

        parts = line.split()

        if parts[0] == "START":
            LC = int(parts[1])
            print("(AD,01) (C,{})".format(LC))

        elif parts[0] == "DC":
            print(f"{LC} (DL,01)")
            LC += 1

        elif parts[0] == "DS":
            print(f"{LC} (DL,02)")
            LC += int(parts[1])

        elif "='" in line:
            print(f"{LC} (IS) (L)")
            LC += 1

        elif parts[0] in ["LTORG", "END"]:
            print("(AD)")

        else:
            print(f"{LC} (IS)")
            LC += 1