a =  int(input("enter your number a number"))
if a < 256:
    b= a % 16 #remainder
    print(b)
    c= a // 16 # whole number
    print(c)
    if a>9:
        if b == 10:
            b="a"
        elif b == 11:
            b= "b"
        elif b == 12:
            b="c"
        elif b == 13:
            b = "d"
        elif b == 14:
            b = "e"
        elif b == 15:
            b= "f"
        if c == 10:
            c="a"
        elif c == 11:
            c= "b"
        elif c == 12:
            c="c"
        elif c == 13:
            c = "d"
        elif c == 14:
            c = "e"
        elif c == 15:
            c= "f"
    
    d= str(c)+str(b)
    print(d)
else:
    e = hex(a)
    print(e[2:])
