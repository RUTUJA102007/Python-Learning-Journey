##assignment2 problems  code
# ##Q.NO.1
# salary = int(input("enter your salary:"))
# if(salary < 30000):
#     print("final tax on your salary:", salary * 5/100 )
# elif(salary >= 30000 and salary <= 70000 ):
#     print("final tax on your salary:", salary * 15/100 )
# else:
#     print("final tax on your salary:",salary * 25/100 )

# ##Q.NO.2
# def even(a,b):
#     for i in range(a,b+1):
#      if i % 2 == 0:
#         print(i)
# even(1,11)
###Q.NO.3
# def digits(n):
#     while n > 0:
#         digit = n % 10
#         print(digit)
#         n = n //10
# digits(312)

def digits(n):
  for digit in str(n):
    print(digit)
digits(12345)
