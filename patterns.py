#square pattern 
n = 5
for r in range(n):
    for c in range(n):
        print("*",end=" ")
    print()

n = 3
for r in range(n):
    for c in range(n):
        print("h",end=" ")
    print()  

    n = 4
    for r in range(n):
        for c in range(n):
            print(c+1, end= " ")
        print()    

n = 8
for r in range(n):
    for c in range(n):
        print(chr(65+c), end=" ")
    print()     

 #Hollow square patterns 
n = 5
for r in range(n):
    for c in range(n):
        if r == 0 or r == n-1 or c == 0 or c == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()  

                           