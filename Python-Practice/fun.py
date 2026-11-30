# #conditional statements
# #if,elif,else
# age = 15

# if age >= 18 :
#     print("you are eligible to vote:")
#     print("you can drive.")
# else:
#     print("you cannot vote")

# color = input("enter color:")

# if color == "red":
#     print("stop")
# elif color == "green":
#     print("go")
# elif color == "yello":
#     print("look")
# else:
#     print("wrong color for traffic lights")

# age = int(input("enter your age:"))
# if (age <= 13) :
#     print("child") 
# elif (age >=13 and age<= 18) :
#     print("teenager")
# elif (age>=18):
#     print("adult")
    
####code3
# username = input("enter username:")
# password = input("enter password:")

# if(username == "admin" and password =="pass"):
#    print("LOGIN SUCCESSFULL!")
# elif(username!="admin"):
#    print("wrong username")
# else :
#    print("wrong password")
###code 4(to find the entered no is the multiple if the n)
# n = int(input("enter any number:"))

# if (n % 5 == 0):
#     print("multiple of the 5")
# else:
#     print("not multiple of 5")
###code 5(print if any number is odd or even)
# n = int(input("enter any number:"))

# if (n % 2 == 0):
#     print("even")
# else:
#     print("odd")

##NESTING
# username = input("ENTER USERNAME:")
# password = input("enter password:")

# if(username == "admin" and password == "pass"):
#     print("success")
# else:
#     if(username != "admin"):
#         print("wrong username")
#     else:
#         print("wrong password")

##MATCH CASE
# color = input("enter color:")

# match color:
#    case "Green":
#         print("GO")
#    case "Yellow":
#         print("LOOK")
#    case "Red":
#         print("STOP")
#    case _:
#         print("WRONG COLOR!")

#LOOPS
#infinite loop
# while True:
#     print("hi")

#FINITE LOOP => 5X
# count = 1
# while (count <= 5):
#     print("hello world",count)
#     count += 1
# print("after loop,count = ",count)
##print numbers from 1 to 5
# i = 1 #iterator
# while (i<=5):
#   print(i)
#   i += 1
##print in reverse 5 to 1
# i = 5
# while(i <= 5 and i >= 1):
#  print(i)
#  i -= 1
##2nd approach
# i = 5
# while (i >= 1):
#  print(i)
#  i -= 1
##majority of loops starts with 0
# i = 0
# while(i <= 5):
#     print(i)
#     i += 1
##print multiplication table of any number 'n'.
# i = 1
# n = int(input("enter any number:")) 
# while(i <= 10):
#     print(n * i)
#     i += 1
##another way
# n = int(input("enter any number:"))
# i = 0
# while(i < 10): #0 to 9
#     print(n * (i+1))
#     i += 1
# if we want to print the numbers from 1 to 10, but if any number with is of multiple of 6 comes that time we have to end our loop
##break
# i = 1
# while(i <= 10):
#     if(i % 6 == 0):
#         break
#     print(i)
#     i += 1

# print("OUTSIDE THE LOOP NOW...")
##continue
# i = 1
# while(i <= 10):
#     if( i % 3 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1
# print("outside of the loop!")
##print odd from 1 to 10
# i = 1
# while(i <= 10):
#     if(i % 2 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1
        
# print("outside of the loop!")
###FOR LOOP
# string = "hello"

#in => membership operator
# for var in string:
#     print(var)
##for loop on the nuber of sequence
#for print range from 0 to 4
# for i in range(5):
#     print(i)
## to ahve range from 0 to 5
# for i in range(5):
#      print(i+1)
##to print hello for five times
# for i in range(5):
#     print("hello")
## to count how many "i" present in the word of artificial intelligence
# word = "Artificial Intelligence"
# count  = 0
# for ch in word:
#     if(ch == 'i'):
#      count += 1
# print("count of i=",count)
 
##print vowel count of the given string
# word = "artificial"
# count = 0
# for ch in word:
#  if(ch =="a" or ch =="e" or ch =="i" or ch =="o" or ch =="u"):
#   count += 1
# print("ans=",count)
##RANGE

# for i in range(5):
#     print(i)


# for i in range(2,10,2):
#     print(i)


## to print sum of first n natural numbers
# n = int(input("enter number:"))
# sum = 0

# for i in range(1, n+1):
#     sum += i
# print("sum=",sum)
####FUNCTIONS
# def hello():
#     print("hello")
#     print("from python world")
# hello()
# hello() 

#function defination
# def sum(a,b):
#     s = a + b
#     return s

##function call
# ans = sum(3, 4)
# print(ans)
# ##you can also write
# print(sum(3,4))
# print(sum(10, 5))

##to claculate the average of three numbers
# def num(a,b,c):
#     avg = (a + b +c )/3
#     return avg
# ##function call
# print(num(2, 2, 2))
# print(num(1, 2, 3))
# print(num(5, 10, 15))

###us of default parameter
# def sum(a=1, b):
#     return a + b
# print(sum(5))

##LAMBDA FUNCTION
#to calculate the sum of the numbers
# sum = lambda a,b : a + b
# print(sum(5,5))
#to calculate the average of the given numbers
# avg = lambda a,b: (a+b)/2
# print(avg(4,5))

##TO CLALCULATE THE FACTORIAL
def calc_factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact
n = int(input("enter n:"))
print(calc_factorial(n))
