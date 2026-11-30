##module 2 prac 1 a)1-d array
# import numpy as np
# arr_1d = np.array ([10,20,30,40,50])
# print("1-D array:",arr_1d)
# print("Shape:",arr_1d.shape)
# print("Dimensions:",arr_1d.ndim)
# print("Data Type:",arr_1d.dtype)
# ###output:
# '''
# 1-D array: [10 20 30 40 50]
# Shape: (5,)
# Dimensions: 1
# Data Type: int64
#'''

##module 2 prac 1 b)2-d array
# import numpy as np
# arr_2d=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print("2-d array:")
# print(arr_2d)
# print("Shape:",arr_2d.shape)
# print("Dimensions:",arr_2d.ndim)
# print("Data Type:",arr_2d.dtype)

# ###output:
# '''
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]
# Shape: (3, 3)
# Dimensions: 2
# Data Type: int64
#'''
#-----------------------------------------------------------------


##module 2 prac 2 a)arithematic operations on the single array
# import numpy as np
# arr = np.array([10,20,30,40,50])
# print("Original array:",arr)
# print("Addition(+10):",arr + 10)
# print("Substraction(-5):",arr - 5)
# print("Multiplication(*2):",arr * 2)
# print("Division(/2):",arr / 2)
####output:
# Original array: [10 20 30 40 50]
# Addition(+10): [20 30 40 50 60]
# Substraction(-5): [ 5 15 25 35 45]
# Multiplication(*2): [ 20  40  60  80 100]
# Division(/2): [ 5. 10. 15. 20. 25.]
#=========================================================================

##module 2 prac 2 b)arithematic operations on the two numpy array
# import numpy as np
# arr1 = np.array([10,20,30,40,50])
# arr2 = np.array([1,2,3,4,5])
# print("Array 1:",arr1)
# print("Array2:",arr2)
# print("element wise addition:",arr1 + arr2)
# print("element wise substraction:",arr1 - arr2)
# print("element wise multiplication:",arr1 * arr2)
# print("element wise division:",arr1 / arr2)

# ####output:
# '''
# Array 1: [10 20 30 40 50]
# Array2: [1 2 3 4 5]
# element wise addition: [11 22 33 44 55]
# element wise substraction: [ 9 18 27 36 45]
# element wise multiplication: [ 10  40  90 160 250]
# element wise division: [10. 10. 10. 10. 10.]
# '''

###----------------------------------------------------------------
##module 2 prac 3 a)array creation and slicing
# import numpy as np
# arr = np.array([10,20,30,40,50,60,70,80,90,100])
# print("array:")
# print(arr)
# print("elements from 1st to 5th position:",arr[0:5])
# ####output:
# '''array:
# [ 10  20  30  40  50  60  70  80  90 100]
# elements from 1st to 5th position: [10 20 30 40 50]
# '''

##module 2 prac 3 a)array creation and slicing
# import numpy as np
# ##positive indexing
# students = ["amit","rahul","priya","sneha"]
# print(students[0])
# print(students[2])
# ###output
# '''amit
#    priya'''
# #=================================================

# import numpy as np
# ##negative indexing
# students = ["amit","rahul","priya","sneha"]
# print(students[-1])
# print(students[-3])
# ##output
# '''
# sneha
# rahul
# '''
##==========================================

###indexing in strings
# import numpy as np
# name = "PYTHON"
# print(name[0])
# print(name[4])
# print(name[1])
# ###output:
# '''P
#    O
#    Y
# '''

#==============================================
##indexing in tuple
# marks = (60,70,80,90,100)
# print(marks[0])
# print(marks[3])
# print(marks[1])
# ###output

# '''
# 60
# 90
# 70

# '''
# #===============================

# ###indexong with slicing
# students = ["amit","rahul","priya","sneha","karan"]
# print(students[1:4])
# print(students[:3])
# print(students[2:])
# ###output:
# ['rahul', 'priya', 'sneha']
# ['amit', 'rahul', 'priya']
# ['priya', 'sneha', 'karan']

#===================================
# ###indexing with step
# import numpy as np
# a = np.array([10,20,30,40,50])
# b = np.array([1,2,3,4,5])
# print("addition :",a + b)
# print("substraction:",a - b)
# print("multiplication:",a * b)
# print("division:",a / b)
###output:
# ''''addition : [11 22 33 44 55]
# substraction: [ 9 18 27 36 45]
# multiplication: [ 10  40  90 160 250]
# division: [10. 10. 10. 10. 10.]'''
#------------------------------------------------------------------------------------------------------------------------------------------------------------------

####module 2 prac 4 a)sorting and searching in the array
# fruits = ["cherry","banana","apple","graps","jackfruits"]
# print("fruits:",fruits)
# fruits.sort()
# print(fruits)
# fruits.sort(reverse=True)
# print(fruits)
###output:
# '''
# ['cherry', 'banana', 'apple', 'graps', 'jackfruits']
# ['apple', 'banana', 'cherry', 'graps', 'jackfruits']
# ['jackfruits', 'graps', 'cherry', 'banana', 'apple']
# '''
#-------------------------------------------------------------------------------------------------------------------------------------------------------
##
####module 2 prac 5 a)filtering and maximum value extraction
# import numpy as np
# arr = np.array([15,56,23,98,45])
# print(" original array :")
# print(arr)
# #filtering value greater than 25
# filtered = arr[arr>25]
# print("value greater than 25:",filtered)
# #find maximum value from the filtered array
# max_value = np.max(filtered)
# print("maximum value from filtered array:")
# print(max_value)

#output:
'''
[15 56 23 98 45]
value greater than 25: [56 98 45]
maximum value from filtered array:
98 
'''

#----------------------------------------------------------------------------------------------------------------------------------------------------------
###module 2 prac 6 a)creating a dataframe from a list
# import pandas as pd
# names = ["amit","priya", "rahul", "sneha"]
# df1 = pd.DataFrame(names,columns = ["Names"])
# print(df1)

####OUTPUT:
'''
   Names
0  amit
1  priya
2  rahul
3  sneha
'''
#======================================================
###module 2 prac 6 B)creating a dataframe from a DICTIONARY
# import pandas as pd
# data = { 
#     "NAME":["amit","priya", "rahul", "sneha"],
#     "AGE":[20,21,19,22],
#     "MARKS":[89,90,85,78]
#     }
# df2 = pd.DataFrame(data)
# print("data frame using dictionary:")
# print(df2)
# ###output:
# '''
# data frame using dictionary:
#     NAME  AGE  MARKS
# 0   amit   20     89
# 1  priya   21     90
# 2  rahul   19     85  
# 3  sneha   22     78
# '''

#----------------------------------------------------------------------------------------------------------------------------------
###module 2 prac 7 a)satistical analysis using pandas
# import pandas as pd
# data = {
#     "NAME":["NEHA","PRIYA","SIYA"],
#     "AGE" :[12,19,18],
#     "MARKS" :[78,98,87],
#     "ATTENDANCE":[98,80,56]
# }
# df = pd.DataFrame(data)
# df.to_csv("students.csv", index = False)
# print("csv file created successfully!")
# df = pd.read_csv("students.csv")
# ##display the student dataset
# print("students dataset:")
# print(df)
# ##display statistical summery
# print("\nStatistical summery")
# print(df.describe())
# #calculate the mean
# print("\nMean:")
# print(df["MARKS"].mean())
# ##calculate median
# print(df["MARKS"].median())
# ##calculate mode
# print("\n")
# print(df["MARKS"].mode()[0])
# print("\nMininmum")
# print(df["MARKS"].min())
# print("\nmaximum")
# print(df["MARKS"].max())
# print("\nstandard deviation")
# print(df["MARKS"].std())
# print("\nVariance")
# print(df["MARKS"].var())

#-------------------------------------------------------------------------------------------------------------------------------

##module 2 prac 8 a) series
# import pandas as pd
# data = {
#     "maths":89,
#     "english":98,
#     "computer science":78,
#     "science":88
# }
# series = pd.Series(data)
# print("original series:")
# print(series)
# print("\nmarks in maths:")
# print(series["maths"])
# print("\nmarks in maths and science")
# print(series[["maths","science"]])
# print("/nafter adding an subject called marathi:")
# series ["marathi"]=56
# print(series)
# print("\n after modifying the marks of english")
# series["english"]=100
# print(series)
# print("\after deleting or droping the subject cs:") 
# series = series.drop("computer science")
# print(series)

# ##output:
# original series:
# maths               89
# english             98
# computer science    78
# science             88
# dtype: int64

# marks in maths:
# 89

# marks in maths and science
# maths      89
# science    88
# dtype: int64
# /nafter adding an subject called marathi:
# maths               89
# english             98
# computer science    78
# science             88
# marathi             56
# dtype: int64

#  after modifying the marks of english
# maths                89
# english             100
# computer science     78
# science              88
# marathi              56
# dtype: int64
# fter deleting or droping the subject cs:
# maths       89
# english    100
# science     88
# marathi     56
# dtype: int64

#--------------------------------------------------------------------------

# import pandas as pd
# marks = pd.Series({"amit":23,"priya":98,"neha":50})
# print("original series:")
# print(marks)
# print("\nbollean array")
# condition = marks >= 50
# print(condition)
# print("\n after filtering the value greater than 50 ")
# filterd_value = marks[condition]
# print(filterd_value)
# print("\n marks greater than 75:")
# great75 = marks[marks >= 75]
# print(great75)
# print("\n filtering the value grater than 20 and less than 60")
# condition2 = marks[[marks >=20] and [marks<=60]]
# print(condition2)

import pandas as pd
marks = pd.Series({"neha":45, "amit":56, "priya":90})
print("original series:")
print(marks)
print("marks greater than 50 with boolean array")
condition = marks >= 50
print(condition)
print("filter the marks greater than 50")
filtered_value=marks[condition]
print("filtered value")
print("to print the values greater than 75")
condition1 = marks[marks > 75]
print(condition1)
print("to print the values marks grater than 40 and less than 60")
condition3 = marks[[marks > 40] and [marks < 60]]
print(condition3)