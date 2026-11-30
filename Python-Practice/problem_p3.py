# info = [
#     ("Alice","Maths"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Maths"),
#     ("Bob","Maths"),
#     ("Alice","English"),
#     ("Charlie","English"),
# ]
# for tup in info:
#     print(tup)
##output:
'''
('Alice', 'Maths')
('Bob', 'Science')
('Alice', 'Science')
('Charlie', 'Maths')
('Bob', 'Maths')
('Alice', 'English')
('Charlie', 'English')

'''
##------------------------------
# info = [
#     ("Alice","Maths"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Maths"),
#     ("Bob","Maths"),
#     ("Alice","English"),
#     ("Charlie","English"),
# ]
# for tup in info:
#     print(tup[0]) #displays the name
#     print(tup[1]) #displays the course/subject
##output:  
'''
Alice
Maths
Bob
Science
Alice
Science
Charlie
Maths
Bob
Maths
Alice
English
Charlie
English
'''
#----------
# info = [
#     ("Alice","Maths"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Maths"),
#     ("Bob","Maths"),
#     ("Alice","English"),
#     ("Charlie","English"),
# ]
# unique_courses = set()

# for tup in info:
#     unique_courses.add(tup[1]) ##courses
# print(unique_courses)
##output:{'Maths', 'Science', 'English'}
##-----------------------------
# info = [
#     ("Alice","Maths"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Maths"),
#     ("Bob","Maths"),
#     ("Alice","English"),
#     ("Charlie","English"),
# ]
# courses_set = set()
# for name,course in info:
#     print(name, course)
##output:
'''
Alice Maths
Bob Science
Alice Science
Charlie Maths
Bob Maths
Alice English
Charlie English
'''
##---------------------
# info = [
#     ("Alice","Maths"),
#     ("Bob","Science"),
#     ("Alice","Science"),
#     ("Charlie","Maths"),
#     ("Bob","Maths"),
#     ("Alice","English"),
#     ("Charlie","English"),
# ]
# for name,course in info:
#     if(course == "English"):
#         print(name)
##output:
'''
Alice
Charlie
'''
##-----------------------
info = [
    ("Alice","Maths"),
    ("Bob","Science"),
    ("Alice","Science"),
    ("Charlie","Maths"),
    ("Bob","Maths"),
    ("Alice","English"),
    ("Charlie","English"),
]
dict = {}
for name,course in info:
    if(dict.get(name) == None):
        dict.update({name: set()})
        dict[name].add(course)
    else:
        dict[name].add(course)

print(dict)
##output:{'Alice': {'Maths', 'English', 'Science'}, 'Bob': {'Maths', 'Science'}, 'Charlie': {'Maths', 'English'}}
