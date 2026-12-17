1.# print each character 

name = input("enter a string: ")
for i in range(len(name)):
    print(name[i])

2.#reverse a string

name = input("enter a string: ")
rev = "" 
for i in range(len(name)-1, -1, -1):
    rev = rev + name[i]
print(rev)

3.# palindrome string 
name = input("enter a string: ")
reverse = ""
for i in range(len(name)-1, -1, -1):
    rev += name[i]
if name == rev:
        print("It is a palindrome")
else:
     print("It is not a palindrome")

4.#count characters in a string 

name = input("enter a sentence: ")
count = 0
for i in range(len(name)):
     if name[i] == " ":
          name = name + 1
print("spaces:", name)

5.# count vowels 

name = input("enter a string: ")
name = 0 
for i in range(len(name)):
     if name[i] == 'a' or name[i] == 'e' or name[i] == 'i' or name[i] == 'o' or name[i] == 'u':
          name = name + 1
print("vowels:", name) 

6.# count a character 

name = input("enter a string: ")
ch = input("enter a character: ")
name = 0
for i in range(len(name)):
     if name[i] == ch: 
        name = name + 1
print("name:", name)


7.# replace a character with *

name = input("enter a string: ")
result = ""
for i in range(len(name)):
     if name[i] == 'a':
          result = result + '*'
     else: 
          result = result + name[i]
     print(result)

8.# count digits in a string 

name = input("enter a string: ")
count = 0
for i in range(len(name)):
     if name[i] == '0' or name[i] == '1' or name[i] == '2' or name[i] == '3' or name[i] == '4' or name[i] == '5':
          count = count + 1
print("digits:", count) 

9.# sum of digits 

num = input("enter a number: ")
total = 0
for i in range(len(num)):
     total = total + int(num[i])
print("sum:", total)

10.# print even numbers from 1 to 20 

for i in range(1,21):
     if i % 2 == 0:
          print(i)




           