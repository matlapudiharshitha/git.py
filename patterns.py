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

    #Right angled trianagle pattern 
n = 5                            
for r in range(n):
    for c in range(r+2):
        print("*", end=" ")
    print()   

#Equilateral triangle pattern 
n = 6
for r in range(n):
    for s in range(n-r-1):
        print(" ", end=" ")
    for c in range(2*r+1):
        print("*", end=" ")
    print()             


#Hallow Equilateral triangle 
n = 5
for r in range(n):
    for s in range(n-r-1):
        print(" ", end=" ")
    for c in range(2*r+1):
        if c == 0 or c == 2*r or r == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()                

                           
