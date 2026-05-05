START 100
A      DC 01      ; sample program

LOAD   A
LOAD   C          ; c variable

ORIGIN 500
ADD    ='5'

ORIGIN A+4
MULT   ='10'
ADD    L

ORIGIN 900
LTORG
='5'
='10'

L      ADD ='5'

ORIGIN A+10
ADD    B

B      DS 4
C      EQU B

A1     DS 7       ; renamed (was duplicate A)

END