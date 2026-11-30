# a = 10
# b = 5
# # print(a + b)
# # print(a - b)
# # print(a / b)
# # print(a % b)
# # print(a ** b)

# ## relational operator
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)
# print(a != b)
# print( a == b)
# a = 10
# a += 10
# print(a)
##logical operator
##NOT OPERATION
# var = False
# print(not(var))
# print(not(5>10))
##AND operation
# print((10 > 5) and (5 > 3))
# print((10 > 5) and (10 > 15))
##OR OPERATOR
# 
# a = 10
# b = 5
# print(type(a/5))
# ans = 5 + 10.0
# print(type (ans))
# ans = int(5 + 10.0)
# print(type(ans))
##type conversion
# ans1 = 5 + 10.0
# print(ans1, type(ans1))
##type casting
# ans2 = int( 5 + 10.0)
# print(ans2, type(ans2))
# print()
# val = bool(10)
# print(val, type(val))
# val = bool(-10)
# print(val , type(val))
##input in python
# a = int(input("enter value of a :"))
# print(a)
# username = input("enter your name :")
# print("welcome",username)

#su of two numbers
# a= int(input("enter a:"))
# b = int(input("enter b:"))
# sum = a + b
# print(sum)

# 10

## average of two numbers
# a = float(input("enter a:"))
# b = float(input("enter b:"))
# avg = (a+b) / 2
# print(avg)

##conditional statements
# age = 12
# if age >= 18 :
#     print("you are eligible to vote!!")
#     print("you can drive")
# else:
#     print("you cannot vote")

# color = input("enter the color:")
# if color == "red":
#     print("stop")
# elif color == "Green":
#     print("go")
# elif color == "yellow":
#     print("look")
# else :
#     print("wrong colour for the traffic light")

# age = int(input("enter your age:"))
# if (age<=13):
#     print("child")
# elif (age >= 13 and age <= 18):
#     print("teenager")
# elif(age > 18):
#     print("adult")

##
# username = input("enter username:")
# password = input("enter password:")
# if(username == "admin" and password == "pass"):
#     print("LOGIN SUCCESSFUL!")
# elif(username != "admin"):
#     print("wrong username")
# else:
#     print("wrong password")
##to find out the entered number n is the multiple of the 5 .
# n = int(input("enter any number:"))
# if (n % 5 == 0):
#     print("multiple of 5")
# else:
#     print("not multiple of 5")

##nesting
# username = input("enter username")
# password = input("enter password")
# if (username == "admin" and password == "pass"):
#     print("success")
# else :
#     if(username != "admin"):
# #         print("wrong username")
# #     else:
# #         print("wrong password")

# # #
# color = input("enter color:")
# match color:
#  case "green":
#   print("go")
#  case "yellow":
#   print("look")
#  case "red":
#   print("stop")
#  case _:
#   print("wrong color!!")

#while loop
#finite loop

# count = 1
# while (count <= 5):
#     print("hello world!")
#     count += 1
# print("after loop,count=",count)

# count = 1
# while (count <= 5):
#     print(count)
#     count += 1

# count = 5
# while (count >= 1):
#     print(count)
#     count -= 1
##printmultiplication of any number n 
# i = 1
# n = int(input("enter any number:"))
# while (i>=1 and i<=10):
#     print(n*i)
#     i +=1


# i = 1
# while(i<=10):
#     if(i % 2 == 0):
#         i += 1
#         continue
#     print(i)   
#     i += 1
# print("outside the loop now...")
###FOR LOOP
# string = "hello"

#in => membership operator
# for var in string:
#     print(var)

# i = 1
# while(i <= 10):
#     if(i % 2 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1
# print("outside the loop")
# i = 0
# while (i <= 10):
#     i += 1
#     if(i % 2 == 0):
#         continue
#     print(i)
# to print the multiplication of any number n
# i = 1
# n = int(input("enter any number:"))
# while( i >= 1 and i <= 10):
#     print(n * i)
#     i += 1
# i = 1
# while(i <= 10):
#     if(i % 6 == 0):
#         break
#     print(i)
#     i  += 1
# print("outside the loop now!")

# i = 1
# while (i <= 10 ):
#     if (i % 3 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1
# print("outside the loop!")
# i = 1
# while(i<=10):
#     print(i)
#     i += 2

# i = 1
# while(i <= 10):
#     if(i % 2 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1
# print("outside the loop")

# i = 0
# while (i <= 10):
#     i += 1
#     if (i % 2 == 0):
#         continue
#     print(i)

# string = "hello"
# for var in string:
#     print(var)

# for i in range(5):
#  print(i)

# for i in range(5):
#     print("hello")

# word = "ARTIFICIAL INTELLIGENCE"
# count = 0
# for ch in word:
#     if (ch == 'I'):
#         count += 1
# print("count of i=",count)

# word = "artificial"
# count = 0
# for ch in word:
#     if(ch =='a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'):
#         count += 1
# print("ans = ", count)

# for i in range(5):
#     print(i)

# for i in range(1,10,2):
#     print(i)

# sum = 0
# for i in range (1, 6):
#     sum += 1
#     print("sum =",sum)

# n = int(input("enter the number:"))
# sum = 0 
# for i in range(1, n+1):
#     sum += i
# print("sum=",sum)

# def hello():
#     print("hello")
#     print("from the python world")
# hello()
# hello()

# def sum(a,b):
#     s = a + b
#     return s
# ans = sum(3,4)
# print(ans)
# print(sum(5,5))
# print(sum(10,10))

# def cal_avg(a,b,c):
#     sum = a + b + c
#     return sum/3
# print(cal_avg(2,2,2))

# def num(a,b,c):
#     avg = (a + b + c) / 3
#     return avg
# print(num(5,5,5))

# def sum(a=1, b):
#     return a + b
# print(sum(5))
# #### above is the error code

# sum = lambda a,b: a+b 
# print (sum(5,5)) 

# word = "python"
# print(len(word))

# word1 = "i love"
# word2 = "python"
# print(word1 +" "+ word2)

# word = "python"
# print(word[0])

# word = "python"
# for ch in word :
#     print(ch)


