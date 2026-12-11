#0 1 1 2 3 5 8 13...

a = 0
b = 1

while a < 50:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
