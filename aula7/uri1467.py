import sys

for linha in sys.stdin:
    A, B, C = map(int, linha.split())

    if A != B and A != C:
        print('A')
    elif B != A and B != C:
        print('B')
    elif C != A and C != B:
        print('C')
    else:
        print('*')