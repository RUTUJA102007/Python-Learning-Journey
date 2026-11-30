# class Student:
#     subject = "Pyhton"
# stu1 = Student()
# print(stu1)
##output:<__main__.Student object at 0x00000200AF306A50>
##this the memory location of the object stu1
##----------------------
# class Student:
#     subject = "Python"
#     college = "ABC"
#     year = "4th year"

# stu1 = Student()
# stu2 = Student()
# print(stu1.subject , stu1.college, stu1.year)
# print(stu2.subject , stu2.college, stu2.year)
##output:
##Python ABC 4th year
##Python ABC 4th year

###--------------------------
# class Student :
#     subject = "Pyhton"
#     college = "ABC"
#     year = "4th year"
# stu1 = Student()
# l = [1,2]
# print(type(l))
# print(type(stu1))
##output:
'''
<class 'list'>
<class '__main__.Student'>

'''
##------------------------------
# class Student:
#     def __init__(self):
#         print("constructr was called...")

# stu1 = Student()
##output:constructr was called...

class Student:
    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa

stu1 = Student("rahul",       9.0)
stu2 = Student("urvashi", 8.4)
stu3 = Student("Shraddha",9.2)

print(stu1.cgpa)
print(stu2.name)
print(stu3.name)