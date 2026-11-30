##we  cannot  change the particular value of the string using the indexing 
# word = "python"
# word[2] = 'h'
# print(word[2])
##this code will give an error

###slicing
# word = "Python"
# print(word[2:4])
##output:th

# ##
# word = " i study from apna college"
# print(word[13:26])
# ##output:apna college
# print(word[13:len(word)])
# ##output:apna college
# print(word[13:])
# ##output : apna college
# print(word[:])
# ##output: i study from apna college
# print(word[-4:-2])

# ### NORMAL formatting 
# a = 10
# b = 30
# sum = a + b
# print("sum is {} ".format(sum))
# ##output : sum is 40
# print("language is {}".format("python"))
# ##output: language is python
# print("sum of {} & {} is {}".format(a, b, sum))
##output: sum of 10 & 30 is 40
### index based formatting  
# print("sum of {1} & {2} is {0}".format(a, b, sum))             
##output: sum of 30 & 40 is 10
##value based formatting
# print ("values of vars {a} & {b}".format(a=5, b=10))
##output: values of vars 5 & 10
# print("{a}values of vars {a} & {b}".format(a=5, b=10))
##output: 5values of vars 5 & 10
###F -  strings -3.6
# a = 5
# b = 10
# print(f"sum of {a} 7 {b} is {a +b}")
# print(f"average of {a} & {b} is {(a + b)/2}")

##lists
# marks = [99,89,100,65,92]
# # print(marks)  ##output:[99, 89, 100, 65, 92]
# # print(len(marks))  ##output: 5
# # print(marks[1])  ##output:89
# # print(marks[6])  ##output: error
# marks[2]=21
# print(marks) ##output : [99, 89, 21, 65, 92]
# print(type (marks))  ##output: <class 'list'>

# marks = [99,89,100,65,92,"abc",100.99]
# # print(marks[5:])
# # ##output: ['abc', 100.99]
# # print(marks[0:5])
# # ##output:[99, 89, 100, 65, 92]
# # print(marks[5:len(marks)])
# # ##output: ['abc', 100.99]
# # print(marks[5:])
# ##output: ['abc', 100.99]
# print(marks[-5:-2])
# # output:[100, 65, 92]


# ###list methods
# #append
# nums = [1,2,3]
# nums.append(4)
# print(nums)
# ##output:[1, 2, 3, 4]
# #insert(idx, val)
# nums.insert(2,10)
# print(nums)
# ##output: [1, 2, 10, 3, 4]
# ##sort in ascending order
# nums.sort()
# print(nums)
# ##output:[1, 2, 3, 4, 10]
# ##sort in descending order
# nums.sort(reverse=True)
# print(nums)
# ##output : [10, 4, 3, 2, 1]

###loops with list
##FOR LOOP
# nums = [1,2,3,4,5]

# for val in nums:
#     print(val)
# ##output:
# '''
# 1
# 2
# 3
# 4
# 5'''

##IF WE WNAT TO FIND THE INDEX OF THE ANY NUMBER PRESENT IN THE LIST.
# nums = [1,2,3,10,4]

# x = 10
# idx = 0

# for val in nums:
#     if(val == x):
#         print(f"x found at idx={idx}")
#         break
#     idx += 1

# ##output : x found at idx=3

# nums = [1,2,3,10,4]

# x = 10
# idx = 0

# for val in nums:
#     if(val == x):
#         print(f"{x} found at idx={idx}")
#         break
#     idx += 1
##we also called this linear search
##output : 10 found at idx=3

####TUPLE#####
# tup = (1,2,3,4,5)
# print(tup)
# print(type(tup))
# print(len(tup))
# #output:
''' 
(1, 2, 3, 4, 5)
<class 'tuple'>
5
'''


# tup = (1,2,3,4,5,"abc",3.142)
# print(tup)
# print(type(tup))
# print(len(tup))
# ##output:
# '''
# (1, 2, 3, 4, 5, 'abc', 3.142)
# <class 'tuple'>
# 7
# '''

# tup = (1,2,3,4,5,"abc",3.142)
# tup[2] = 10
# print(tup[2])
##OUTPUT: TypeError: 'tuple' object does not support item assignme nt

# tup = (1) ## python interprets it as expression
# print(type(tup))
# ##output: <class 'int'>


# tup = ("abc") ## python interprets it as expression
# print(type(tup))
# ##output: <class 'str'>

# tup = (1,) 
# print(type(tup))
# ##output:<class 'tuple'>

# ##slicing in the tuple 
# tup = (1,2,3,4,5)
# print(tup[0:3])
# print(tup[:3])
# print(tup[:])
###output:
'''(1, 2, 3)
(1, 2, 3)
(1, 2, 3, 4, 5)
'''

####LOOPS FOR THE TUPLES
# tup = (1,2,3,4,5)

# for val in tup:
#     print(val)
# ##output :-
# '''
# 1
# 2
# 3
# 4
# 5
# '''
#-------------------
# tup = (1,2,3,4,5)
# sum = 0
# for val in tup:
#     sum += val
# print(f"sum of val is {sum}")
##output: sum of val is 15
##--------------------
# tup = (1,2,3,4,2,2,4)

# print(tup.index(2))
# ##output:1
#-------
# tup = (1,2,3,4,2,2,4)
# print(tup.count(2))
##output:3

###dictionary
##input:-
# info = {
#     "name" : "Rutuja",
#     "cgpa" : "9.18",
#     "subjects" : ["maths", "science"],
#     3.142 : 'pi'
# }
# print(info)
# print(type(info))
# print(info["name"])
# print(info[3.142])
##output:- 
'''
{'name': 'Rutuja', 'cgpa': '9.18', 'subjects': ['maths', 'science']}
<class 'dict'>
Rutuja
pi

'''
# info = {
#      "name" : "Rutuja",
#      "cgpa" : "9.18",
#      "subjects" : ["maths", "science"],
#      3.142 : 'pi'
# }
# info["cgpa"] = 9.67
# print(info["cgpa"])

###set
# s = {1,2,2,2,3}
# print(s)
# print(type(s))
# print(len(s))
##output:
'''
{1, 2, 3}
<class 'set'>
3
'''
###--------------
# s = {1,2,2,2,3}
# s.add(10)
# print(s)
#output:{10, 1, 2, 3}
#------------
# s = {1,2,2,2,3}
# empty_set = {}
# print(type(empty_set))
##output:<class 'dict'>
##-----------
# s = {1,2,2,2,3}
# empty_set = set()
# print(type(empty_set))
#output:<class 'set'>
#----------------
# s = {1,2,2,2,3}
# s.add(10)
# s.remove(1)
# print(s)
##output: {10, 2, 3}
#---------
# s = {1,2,2,2,3}
# s.clear()
# print(s)
##output:set()
#-------------
# s = {1,2,2,2,3}
# print(s)
# s.pop()
# print(s)
##output:
'''
{1, 2, 3}
{2, 3}
'''
#------------------
s1 = {1,2,3,4,5}
s2 = {4,5,6,8,9,10}
print("union:")
print(s1.union(s2))
print("intersection: ")
print(s1.intersection(s2))
##output:
'''
union:
{1, 2, 3, 4, 5, 6, 8, 9, 10}
intersection:
{4, 5}

'''
#----------------------
