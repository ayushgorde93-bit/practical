'''
Q. Generate Symbol table, Literal table, Pool table &amp; Intermediate code of a two-pass
Assembler for the given source code.
'''

# ---------------- TWO PASS ASSEMBLER : PASS-1 ----------------
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "assign1sample.asm")

# ---------- MNEMONIC OPCODE TABLE ----------
MOT = {
    "START": ("AD", 1), "END": ("AD", 2), "ORIGIN": ("AD", 3),
    "LTORG": ("AD", 4), "EQU": ("AD", 5),
    "DC": ("DL", 1), "DS": ("DL", 2),
    "LOAD": ("IS", 1), "ADD": ("IS", 2), "MULT": ("IS", 3)
}

SYMTAB, LITTAB, POOLTAB = [], [], [0]
ERRORS, WARNINGS = [], []

# ---------- TABLE HELPERS ----------
def sym_idx(s):
    return next((i for i,x in enumerate(SYMTAB) if x["sym"]==s), -1)

def add_sym(s,a=-1):
    i=sym_idx(s)
    if i==-1: SYMTAB.append({"sym":s,"addr":a})
    elif SYMTAB[i]["addr"]==-1 and a!=-1: SYMTAB[i]["addr"]=a

def sym_addr(s):
    i=sym_idx(s)
    return None if i==-1 or SYMTAB[i]["addr"]==-1 else SYMTAB[i]["addr"]

def add_lit(l):
    for i,x in enumerate(LITTAB):
        if x["lit"]==l and x["addr"]==-1: return i
    LITTAB.append({"lit":l,"addr":-1})
    return len(LITTAB)-1

def eval_expr(e):
    if e.isdigit(): return int(e)
    if '+' in e:
        s,k=e.split('+'); b=sym_addr(s.strip())
        return None if b is None else b+int(k)
    if '-' in e:
        s,k=e.split('-'); b=sym_addr(s.strip())
        return None if b is None else b-int(k)
    return sym_addr(e)

def assign_lit(LC, IC):
    for i in range(POOLTAB[-1], len(LITTAB)):
        if LITTAB[i]["addr"]==-1:
            LITTAB[i]["addr"]=LC
            IC.append(f"{LC:03d}  (DL,01)  (C,{LITTAB[i]['lit'][2:-1]})")
            LC+=1
    POOLTAB.append(len(LITTAB))
    return LC

# ---------- PASS-1 ----------
def pass1():
    LC, defined, used = 0, set(), set()
    IC = ["INTERMEDIATE CODE (PASS 1)", "-"*35]

    for ln,raw in enumerate(open(SRC),1):
        line=raw.split(";")[0].strip()
        if not line or line.startswith("='"): continue
        t=line.split()

        label,mnem,op = ("-",t[0],"-") if len(t)==1 else \
                        (t[0],t[1],t[2]) if len(t)==3 else ("-",t[0],t[1])
        mnem=mnem.upper()

        if label!="-":
            if sym_idx(label)==-1: add_sym(label,LC); defined.add(label)
            elif SYMTAB[sym_idx(label)]["addr"]!=-1:
                ERRORS.append(f"Line {ln}: Duplicate symbol {label}")
            else: SYMTAB[sym_idx(label)]["addr"]=LC; defined.add(label)

        if mnem=="START":
            LC=int(op); IC.append(f"     (AD,01)  (C,{LC})")

        elif mnem=="DC":
            IC.append(f"{LC:03d}  (DL,01)  (C,{op})"); LC+=1

        elif mnem=="DS":
            IC.append(f"{LC:03d}  (DL,02)  (C,{op})"); LC+=int(op)

        elif mnem=="ORIGIN":
            IC.append(f"{LC:03d}  (AD,03)  (S,{op})")
            base = op.split('+')[0].split('-')[0]
            if not base.isdigit():
                used.add(base)
            v=eval_expr(op)
            if v is None: ERRORS.append(f"Line {ln}: Undefined symbol in ORIGIN")
            else: LC=v

        elif mnem=="EQU":
            IC.append(f"{LC:03d}  (AD,05)  (S,{label})  (S,{op})")
            v=eval_expr(op)
            if v is None: ERRORS.append(f"Line {ln}: Undefined symbol in EQU")
            else: add_sym(label,v); defined.add(label)

        elif mnem=="LTORG":
            IC.append(f"{LC:03d}  (AD,04)")
            LC=assign_lit(LC,IC)

        elif mnem=="END":
            LC=assign_lit(LC,IC)
            IC.append(f"{LC:03d}  (AD,02)")
            break

        elif mnem not in MOT:
            ERRORS.append(f"Line {ln}: Invalid mnemonic {mnem}")

        else:
            cls,opc=MOT[mnem]
            if op.startswith("='"):
                li=add_lit(op)
                IC.append(f"{LC:03d}  ({cls},{opc:02d})  (L,{li+1})")
            else:
                used.add(op); add_sym(op,-1)
                IC.append(f"{LC:03d}  ({cls},{opc:02d})  (S,{op})")
            LC+=1

    for s in used:
        if s not in defined: ERRORS.append(f"Symbol not declared: {s}")
    for s in defined:
        if s not in used: WARNINGS.append(f"Symbol declared but not used: {s}")

    # ---------- OUTPUT ----------
    print("\nMNEMONIC OPCODE TABLE")
    print(f"{'Mnemonic':<10} {'Class':<5} {'Opcode':<6}")
    print("-"*25)
    for m,(c,o) in MOT.items():
        print(f"{m:<10} {c:<5} {o:02d}")

    print("\n" + "\n".join(IC))

    print("\nSYMBOL TABLE")
    print(f"{'Idx':<5}{'Symbol':<10}{'Address':<10}")
    for i,s in enumerate(SYMTAB,1):
        print(f"{i:<5}{s['sym']:<10}{s['addr']}")

    print("\nLITERAL TABLE")
    print(f"{'Idx':<5}{'Literal':<10}{'Address':<10}")
    for i,l in enumerate(LITTAB,1):
        print(f"{i:<5}{l['lit']:<10}{l['addr']}")

    print("\nPOOL TABLE")
    for i,p in enumerate(POOLTAB):
        print(i,"->",p)

    print("\nERRORS")
    print("\n".join(ERRORS) if ERRORS else "No errors")

    print("\nWARNINGS")
    print("\n".join(WARNINGS) if WARNINGS else "No warnings")

pass1()