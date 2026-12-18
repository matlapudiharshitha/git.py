1.#checking weather a number is positive negative or zero
num = int(input("enter a number: "))
if num > 0:
    print("positive number")
elif num < 0:
    print("negative number:")
else:
    print("zero")

2.#checking weather a number is even or odd 
num = int(input("enter a number: "))
if num % 2 == 0:
    print("even number") 
else:
    print("odd number")

3.#finding the largest of two numbers 
a = int(input("enter first number: "))
b = int(input("enter second number: "))
if a > b:
    print(a, "is largest")
else:
    print(b, "is largest")

4.#finding the smallest of three numbers
a = 30
b = 20
c = 10    
if a < b and a < c:
    print(a, "is smallest")
elif b < a and b < c:
    print(b, "is smallest")
else:
    print(c, "is smallest")

5.#checking weather a person is eligible to vote or not 
age = int(input("enter your age: "))
if age >= 18:
    print("eligible to vote")
else:
    print("not eligible to vote")

6.#checking weather a year is a leap year or not 
year = int(input("enter a year: "))
if year % 400 == 0:
    print("leap year")
elif year % 100 == 0:
    print("not a leap year")
elif year % 4 == 0:
    print("leap year")
else:
    print("not a leap year")


7.#checking weather a student passed or a faild
marks = int(input("enter marks: "))
if marks >= 35:
    print("pass")
else:
    print("fail")  

8.#checking weather a character is vowel or consonant 
ch = input("enter a character: ")
if ch in "aeroPLANE":
    print("vowel")
else:
    print("consonant")

9.#print numbers from 1 to 20 
for i in range(1, 21):
    print(i) 

10.#print all even numbers from 1 to 50
for i in range(1, 51):
    if i % 2 == 0:
        print(i) 

11.#print all odd numbers from 1 to 30 
for i in range(1, 31):
    if i % 2 != 0:
        print(i)

12.#find the sum of numbers from 1 to 10 
total = 0
for i in range(1, 11):
    total = total + i
print(total) 

13.#find the sum of all even numbers from 1 to 20 
total = 0
for i in range(1, 21):
    if i % 2 == 0:
        total = total + i
print(total) 

14.#counting how many even numbers are present in a list 
nums = [2, 5, 4, 6, 8, 19, 21]
count = 0
for i in range(len(num)):
    if num[i] % 2 == 0:
        count = count + 1
print(count)

15.#counting how many oddnumbers are present in a list 
nums = [1, 5, 6, 3, 4, 8, 9]
count = 0
for i in range(len(nums)):
    if nums[i] % 2 != 0:
        count = count + 1
print(count)    

16.#finding the largest number in the list 
nums = [1, 2, 4, 7, 10, 12, 56, 44, 45]
max = nums[0]
for i in range(len(nums)):
    if nums[i] > max:
        max = nums[i]
print(max)

17.#finding the smallest number in a list 
nums = [6, 1, 4, 15, 65, 89]
min = nums[0]
for i in range(len(nums)):
    if nums[i] < min:
        min = nums[i]
print(min)

18.#counting how many positive numbers are present in a list 
nums = [5, 6, -4, -7, 19, 11, 4]
count = 0
for i in range(len(nums)):
    if nums[i] > 0:
        count = count + 1
print(count)

19.#finding the sum of all numbers in a list 
nums = [19, 20, 40, 56, 26, 50]
total = 0
for i in range(len(nums)):
    total = total + nums[i]
print(total)

20.#print numbers greater than 10 from the list 
nums = [2, 4, 6, 8, 19, 39, 50, 40]
for i in range(len(nums)):
    if nums[i] > 10:
        print(nums[i])

21.#printing all elements from a list using a double for loop        
nums = [[10, 20], [30, 40], [50, 60]]
for i in range(len(nums)):
    for j in range(len(nums[i])):
        print(nums[i][j])

22.#find the largest number in a list using a double for loop
nums = [1, 3, 5, 7, 10, 40, 55]
max = nums[0]
for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[j] > max:
            max = nums[j]
print(max)

23.#finding the smallest number in a list using double for loop 
nums = [2, 4, 5, 7, 8, 10, 50, 49 ]
min = nums[0]
for i in range(len(nums)):
    for j in range(len(nums)):
        if nums[j] < min:
            min = nums[j]
print(min) 

24.#comapre two lists and print the common numbers
a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 7, 1, 8, 9]
for i in range(len(a)):
    for j in range(len(b)):
        if a[i] == b[j]:
            print(a[i])
            break

25.#finding which numbers are repeated in a list 
nums = [1, 2, 3, 4, 5, 1, 4, 6, 7, 2,]
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == nums[j]:
            print(nums[i])
            break

