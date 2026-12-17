#even or odd number 
num = int(input("enter a number: "))
if num % 2 == 0:
    print("It is even")
else:
    print("It is odd")

#postive or negitive or zero 
num = int(input("enter a number: "))
if num > 0:
    print("positive number")
elif num < 0:
    print("negative number")
else: 
    print("zero")   

#Largest of two numbers 
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))     
if a > b:
    print("A is largest")
else:
    print("B is largest") 

 #Divisible by 5 

num  = int(input("enter a number: ")) 
if  num % 5 == 0:
    print("divisible by 5")
else:
    print("Not divisible by 5")

# largest of three numbers 

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))    
if a > b and a > c:
    print("A is largest")
elif b > a and b > c:
    print("B is largest")
else: 
    print("c is largest")

#vowel or consonant 
ch = input("enter an aeroplane: ") 
if ch == 'a' or ch == 'e' or ch == 'o' or ch == 'u':
    print("vowel")
else:
    print("consonant")

# Divisiblity by 3 and 5 

num = int(input("enter a number: "))
if num % 3 == 0 and num % 5 == 0:
    print("divisible by both 3 and 5")
elif num % 3 == 0:
    print("divisible by 3 only")
elif num % 5 == 0:
    print("divisible by 5 only")
else:
    print("not divisible by 3 and 5")

#loop 
# for i in range(1, 11):
#print(i)
#print numbers from 1 to 10 

for i in range(1, 11):
    print(i)

#print even numbers from 1 to 20 

for i in range(1, 21):
    if i % 2 == 0:
       print(i)

#sum of first 10 natural numbers 

total = 0
for i in range(1, 11):
    total = total + i
print("total:", total)


#count even and odd numbers

even = 0
odd = 0
for i in range(1, 11):
    num = int(input("enter a number: "))
    if num % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
print("even count:", even)
print("odd count:", odd) 
           

