# Lecture 31 : Python Operator Overloading
# Operator Overloading
from os import PRIO_USER
from time import process_time
from tkinter import PROJECTING, W
from typing import Sequence


class myPoint:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return "({0},{1})".format(self.x, self.y)
   
    #Overloading + operator
    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return myPoint(x, y)

    #Overloading - operator
    def __sub__(self, other):
        x = self.x - other.x
        y = self.y - other.y
        return myPoint(x, y)
    
    #Overloading * operator
    def __mul__(self, other):
        x = self.x * other.x
        y = self.y * other.y
        return myPoint(x, y)
    #Overloading / operator
    def __truediv__(self, other):
        x = self.x / other.x
        y = self.y / other.y
        return myPoint(x, y)
    #Overloading // operator
    def __floordiv__(self, other):
        x = self.x // other.x
        y = self.y // other.y
        return myPoint(x, y)
    #Overloading % operator
    def __mod__(self, other):
        x = self.x % other.x
        y = self.y % other.y
        return myPoint(x, y)
    #Overloading ** operator
    def __pow__(self, other):
        x = self.x ** other.x
        y = self.y ** other.y
        return myPoint(x, y)
    #Overloading + operator
    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return myPoint(x, y)
    
    #Overloading < operator
    def __lt__(self, other):
        self_mag = (self.x ** 2) + (self.y ** 2)
        other_mag = (other.x ** 2) + (other.y ** 2)
        return self_mag < other_mag

p1 = myPoint(1, 2)
p2 = myPoint(4, 5)
print(p1 < p2)
print(p1 > p2)
# print(p1 <= p2)
# print(p1 == p2)
# print(p1 >= p2)
print(p1 != p2)
print(p1)
print(p2)
print(p1 + p2)
print(p1 - p2)
print(p1.__sub__(p2))
print(p1.__add__(p2))

#lecture 32 : Python Statements and Comments

# Single line comment
# This is a comment
# Multi line comment
"""
This is a comment
written in
more than just one line
"""

# Statement - Assignment statement
a = 1

#Multiple statement
#Explicit line Continuation -'\'
b = 1 + 2 + 3 + 4 + 5 + \
    6 + 7 + 8 + 9 + 10
print(b)
#implicit line continuation within brackets
c = (1 + 2 + 3 +
     4 + 5 + 6 +
     7 + 8 + 9 +
     10)
print(c)

#Multiple statement in one line using - ';'
d = 1; e = 2; f = 3
print(d, e, f)

#code block (body of a function, loop etc) starts with indentation
# and ends with the first unindented statement
for i in range(10):
    print(i)
    if i == 5:
        break
print("End of the program...")

# Lecture 33 :Python Pass Statement

#Pass is just a placeholder for
#functionality to be added later
Sequence = {'p','a','s','s'}
for val in Sequence:
    pass
print("End of the Program...")

#Lecture 34 : Python Generators

# A simple generator function

def my_generator():
    n = 1
    print('This is printed first')
    #Generator function contains yield statements
    yield n

    n += 1
    print('This is printed second')
    yield n

    n += 1
    print('This is printed at last')
    yield n

a = my_generator()
#Iterrating using next
next(a)
next(a)
next(a)
print("Using for loop...")
for item in my_generator():
    print(item)

#Generators with a loop
def reverse_string(my_string):
    length = len(my_string)
    for i in range(length-1, -1, -1):
        yield my_string[i]

for char in reverse_string("hello"):
    print(char)

#Lecture 35 : Python Decorators
#Demonstration
def make_decorated(func):
    def inner_function():
        print("Decorator function")
        func()
    return inner_function
def simple_function():
    print("Simple function")

decor = make_decorated(simple_function)
decor()


#Another example
def my_smart_div(func):
    def inner_function(a, b):
        if b == 0:
            print("B is zero, so we cannot divide")
            return
        return func(a, b)
    return inner_function

@my_smart_div
def go_divide(a, b):  #Generally, we decorate a function and reassign it as, 
    return a / b   #go_divide = my_smart_div(divide)
print(go_divide(10, 2))
print(go_divide(10, 0))


#Lecture 36 : Python while loop
#Using while loop
i = 3
while i > 0:
    print(i)
    i -= 1

while i < 10:
    print(i)
    i += 1
else:
    print("End of while loop")

#A program to display a pattern using loops

n = 6

n = int(input("Please enter the number of layers: "))
i = 1
while i <= n:
    j = 1
    # printing dots
    while j <= n - i:
        print(".", end="")
        j += 1
    j = 1
    # printing stars
    while j <= 2*i - 1:
        print("*", end="")
        j += 1
    print()
    i += 1

#  A program to display a pattern using loops

n = int(input("Please enter the number of layers...:"))
m = (n+1)/2
i = 1
while i <= n:
    if (i > m):
        b = n-i
        s = 2*(i-m)+1
    else:
        b = i-1
        s = 2*(m-i)+1
    j = 1
    while j <= b:
          print(".", end="")
          j = j + 1
    j = 1
    while j <= s:
          print("*", end="")
          j = j + 1
    print()
    i += 1


#Lecture 37 : Python use of If,elif,else

#if ... elif ... else
age = int(input("Please enter the age of the person..."))
if age < 5:
    print("Too Young")
elif age == 5:
    print("KinderGarten")
elif age >= 5 and age <= 18:
    print("School")
elif age > 18 and age < 60:
    print("Work")
else:
    print("Retired")

#Nested if
num = int(input("Please enter a number..."))
if num >= 0:
    if num == 0:
        print("Zero")
    else:
        print("Positive number")
else:
    print("Negative number")

#in this program, we input a number
#check if the number is positive or
#negative or zero and display it
# an appropriate message is displayed
#this time we use nested if

num = float(input("Please enter a number...:"))
if num >= 0:
    if num == 0:
        print("Zero")
    else:
        print("Positive number")
else:
    print("Negative number")

#Lecture 38: Python Matrix Implementation

# a is 2-D matrix with integers
a = [['Roy',80,75,85,90,95],
      ['Kia',75,80,75,90,100],
      ['San',70,75,80,75,90]]

#b is a nested list but not a matrix
b = [['Roy',80,75,85,90,95],
      ['Kia',75,80,75,90,100],
      ['San',70,75,80,75,90]]
print(a)
print(b)
print()

# creating a dynamic matrix
n = 3
m = 4
a = [0] * n
print (a)
for i in range(n):
    a[i] = [0] * m
print(a)

# Accessing elements of a matrix
print(a)
print(a[0])
print(a[0][1])
print(a[1][2])

#Negative elements from a matrix
print(a)
print(a[-1])
print(a[-1][-2])
print(a[-2][-3])

#change elements of a matrix
print(a)
b =a[0]
print(b)

b[1]=75
print(a)
print(b)

a[2]=['Sam',80,75,80,75,90]
print(a)

# Lecture 39: Python Regular Expressions

#Regular expressions allow you to locate and change
#strings in very powerful ways
#they work in almost exactly the same way in every
# programming language as well

#Regular Expressions (regex) are used to
#1 . Search for a specific string in a large amount of data
#2. Verify that a string has a proper format(Email, Phone number)
#3. Find a string and replace it with another string
#4. Format data into the proper form for importing for example

# import the Regax module
import re

#-------- Was a Match Found -----------

#Search for ape in the string
if re.search("ape", "The ape was at the apex"):
    print("There is an ape")

import re
#---------- GET all Matches ------

#findall() returns a list of matches
#. is used to match any single character or space
print(re.findall("ape.", "The ape was at the apex"))
allApes = re.findall("ape.", "The ape was at the apex")
for i in allApes:
    print(i)

#finditer returns an iterator of matching objects
# you can use to get the location

theStr = "The ape was at the apex"

for i in re.finditer("ape.", theStr):
    #Span returns a tuple
    locTuple = i.span()

    print(locTuple)

    #Slice the match out using the tuple values
    print(theStr[locTuple[0]:locTuple[1]])

import re
#-------- Match 1 of Several letters--------
#Square brackets will match any one of the characters between
#The brackets not included upper and lowercase varieties 
#unless they are listed 

animalStr = "Cat rat mat fat pat"

allAnimals = re.findall("[crmfp]at", animalStr)
for i in allAnimals:
    print(i)
print()

# Use ^ to denote any character but watever characters are
# betweens the brackets
animalStr = "Cat rat mat fat pat"
someAnimals = re.findall("[^crmfp]at", animalStr)
for i in someAnimals:
    print(i)

print()


import re
#------------ Solving BlackSlash Problems-------

#Regex use the backslash to escape special characters
# and Python does the same inside strings which causes 
# issues

# Lets try to get "//stuff" out of a string

randStr = "Here is \\stuff"

#This wont find it
print(re.findall("\\stuff", randStr))

#This does, but we have to put in 4 slashes which is
#messy
print(re.findall("\\\\stuff", randStr))
print("Find \\stuff :", re.search("\\\\stuff", randStr))

#You can get around this by using raw strings
#dont blackSlashes as special 

import re
#------------- Matching any single Number-------
#\d can be used instead of 9 [0 9]
#\D is the same as [^0-9]

randStr = "123abc#456"
print(re.findall("\d", randStr))
print(re.findall("\D", randStr))

import re
#------------- Matching Multiple Numbers--------
#you can match multiple digits by following the \d with {numofValues}

#Match 5 numbers only
if re.search("\d{5}", "12345"):
    print("Found a match!")
else:
    print("Not matched!")

#You can also match within a range 
#Match values that are between 5 and 7 digits
numStr = "123 12345 1234567"

print(" Matches :", len(re.findall("\d{5,7}", numStr)))

import re 

#---------------Matching WhiteSpace ----------
# \s is the Same as [\f\n\r\t\v]
# \S is the Same as [^\f\n\r\t\v]

#Check for valid first and last name with a space
if re.search("\S \S", "123 12345 1234567"):
    print("Found a match!")
else:
    print("Not matched!")




#Lecture 40 : Python List Comprehension

#Iterating a string through a for loop and adding the letters a list
h_letters = []

for letter in "human":
    h_letters.append(letter)
print(h_letters)

#Using list comprehension
h_letters = [letter for letter in "human"]
print(h_letters)

#Using list comprehension with a condition
even_letters = [letter for letter in "human" if letter != "a"]
print(even_letters)

#list Comprehension vs Lambda Functions
h_letters = list(map(lambda x: x, "human"))
print(h_letters)

#if with list comprehension
number_list = [ X for x in range(10) if x%2 == 0]
print(number_list)

#Nested if with list comprehension
num_list = [ x for x in range(100) if x%2 == 0 if x%5 == 0]
print(num_list)

#if ..Else with list comprehension
obj = ["Even" if i%2==0 else "Odd" for i in range(10)]
print(obj)

#transposing a matrix using a list comprehension
matrix = [[1,2,3],[4,5,6],[7,8,9]]
transpose = [[row[i] for row in matrix] for i in range(3)]
print(transpose)

#Lecture 41: Python Recursion.

def fact(n):
    if n <=1:
        return 1
    return n * fact(n-1)

print("Factorial of 5 is",fact(5))

#Lecture 42: Python Input, Output And Import

#Print function and its usage
print("This sentence is output to the screen")
#Output: This sentence is output to the screen

a = 5

# print('The value of a is' + str(a))
print('The value of a is',a)
#Output: The value of a is 5

print(1,2,3,4)
#Output: 1 2 3 4

print(1,2,3,4,sep='*')
#Output: 1*2*3*4*

print(1,2,3,4,sep='*',end='&')
#Output: 1*2*3*4&

print('I Love {0} and {1}'.format('Python','Java'))
print('I Love {1} and {0}'.format('Python','Java'))  
#Output: I Love Python and Java

# input
x = input("Enter a value of number: ")
print(x)

#importing module
import math #mainly done at the top of the program
print(math.pow(int(x),2))

#Lecture 43: Python Shallow And Deep Copy

list1 = [[1,2,3],[4,5,6],[7,8,9]]
list2 = list1
print("list1 -> ",list1)
print("List2 -> ",list2)
print("id of list1 -> ",id(list1))
print("id of list2 -> ",id(list2))

list1.append([10,11,12])
print("list1 -> ",list1)
print("List2 -> ",list2)

#Creating a copy using shallow Copy
import copy

old_list = [[1,2,3],[4,5,6],[7,8,9]]
new_list = copy.copy(old_list)
print("old_list -> ",old_list)
print("new_list -> ",new_list)

#Adding elements to the old_list using shallow copy
old_list.append([10,11,12])
print("old_list -> ",old_list)
print("new_list -> ",new_list)

#Adding new nested object using shallow copy
old_list[1][2] = 'AA'
print("old_list -> ",old_list)
print("new_list -> ",new_list)
old_list[3][1] = 'BB'
print("old_list -> ",old_list)
print("new_list -> ",new_list)

#Copying a list using deepcopy()
import copy
old_list = [[1,2,3],[4,5,6],[7,8,9]]
new_list = copy.deepcopy(old_list)

print("old_list -> ",old_list)
print("new_list -> ",new_list)

#Adding a new nested object in the list using Deep Copy
old_list[1][0] = 'BB'
print("old_list -> ",old_list)
print("new_list -> ",new_list)




#Lecture 44: Python Lamda Function

a = lambda x:x*2
          #in Python, anonymous function is a function that is defined without a name.
          #it is defined by lambda

print("Double of 10 is",a(10))

#Making a new list by taking only the even numbers from the list

mylist = [1,2,3,4,5,6,7,8,9,10]
newlist = list(filter(lambda x: (x%2 == 0), mylist))
          # filter function is called with all the items in the list and a new list
          # is returned which contains items for which the function returns true

#Output : [2, 4, 6, 8, 10]
print(newlist)

#program to double each item in a list using map()
mylist = [1,2,3,4,5,6,7,8,9,10]
newlist = list(map(lambda x: x*2, mylist))

#Output : [2, 4, 6, 8, 10]
print(newlist)

#Lecture: 45 Python Assert

#Assertion without error message
def avg(marks):
    assert len(marks) != 0,"List is empty."
    return sum(marks)/len(marks)

mark1 = [11,22,33]
print("Average of mark1:",avg(mark1))
#This will raise an error because the list is empty
mark1 = []
print("Average of mark1:",avg(mark1))

#using assert with error message
def avg(marks):
    assert len(marks) != 0,"List is empty."
    return sum(marks)/len(marks)

mark2 = [11,22,33,44,55]
print("Average of mark2:",avg(mark2))
mark1 = []
print("Average of mark1:",avg(mark1))

#lecture 46: Python File I/O
file = open("test.txt","w")
file.write("Hello World")
file.close()

file = open("test.txt","r")
print(file.read())
file.close()

file = open("test.txt","a")
file.write("Hello World Again")
file.close()

file = open("test.txt","r")
print(file.read())
file.close()

file = open("test.txt","w")

file.write("Hello World Again")

file.close()

file = open("test.txt","r")

print(file.read())

file.close()

#Lecture 46: Python @Property
#Demostrating the use of @property
class Temp_Celsius:
    def __init__(self, temperature = 0):
        print("Assigning Temperature value")
        self._temperature = temperature

    def convert_to_fahrenheit(self):
        return (self._temperature * 1.8) + 32

    def get_temperature(self):
        print("Getting value")
        return self._temperature

    def set_temperature(self, value):
        if value < -273:
            raise ValueError("Temperature below -273 is not possible")
        print("Setting value")
        self._temperature = value
#Property() is a built-in function, creates and returns object
# property(fget=None, fset=None, fdel=None, doc=None)
#property object has three methods, getter(), setter(), and deleter()
#tempreture = property(get_temperature,set_temperature)
# make empty property
temperature = property()
#assign fget
temperature = temperature.getter(get_temperature)
#assign fset
temperature = temperature.setter(set_temperature)

c = Temp_Celsius(37)
print(c.temperature)
print(c.convert_to_fahrenheit())
c.temperature = 100
print(c.convert_to_fahrenheit())
c.temperature = -300
print(c.convert_to_fahrenheit())
print(c.temperature)
print(c.__dict__["_temperature"])
print(c.__dict__["temp"])

#Lecture 47: Python Decorators
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper
@my_decorator
def say_hello():
    print("Hello!")
say_hello()

#Lecture 48: Python Decorators with Arguments

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function execution")
        func(*args, **kwargs)
        print("After function execution")
    return wrapper

@my_decorator
def add(a, b):
    print("Sum:", a + b)

add(5, 3)

#Lecture 49: Generators in Python
#Generators return values one by one using yield instead of return.

def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for num in count_up(5):
    print(num)

#Lecture 50: Context Managers (with statement)
#Context managers handle resource management automatically.

#Without context manager (problem):
file = open("data.txt", "w")
file.write("Hello Python")
file.close()
#With context manager (best practice):
with open("data.txt", "w") as file:
    file.write("Hello Python")
#----------------------EXIT-----------------------#