#from .. import
import math
from math import cos
from os import PRIO_USER
print(cos(10))
#global variable
globvar = 10
def read1():
    print(globvar)
def write1():
    global globvar
    globvar = 5
def write2():
    global globvar
    globvar = 15
read1()
write1()
read1()
write2()
read1()

#in
a = [1,2,3,4,5]
print(4 in a)
print(44 not in a)

#is 
print(True is True)

# #lambda
# a = lambda X: x*2
# for i in range(1,6):
#     print(i, a(i), sep=":")

#nonlocal
def outer_function():
    a = 5
    def inner_function():
        nonlocal a
        a = 10
        print("Inner function:", a)
    inner_function()
    print("Outer function:", a)

outer_function()

#pass 
def my_function(args):
    pass

#return 
def func_return():
    a = 10
    return a
print(func_return())

#while
i = 5
while(i>0):
    print(i)
    i -= 1

#with
with open ('example.txt', 'w') as my_file:
    my_file.write("Hello, world!")

#yield
def my_generator():
    for i in range(6):
        yield i*i

g = my_generator()
for i in g:
    print(i)









# lecture 7: python tuples
#creating an empty tuples
tuple1 = ()
print(tuple1)

#creating tuples with integer elements
tuple2 = (1, 2, 3, 4, 5)
print(tuple2)

# tuple with mixed datatypes
tuple3 = (101, "hello", 3332.14, "True")
print(tuple3)


#creation of nested tuples
tuple4 = ("points",[1, 2,3], (7,8,6))
print(tuple4)

# tuple can be created without any parentheses
# also called tuple packing
tuple5 = 101,"Anirban", 20000.0,"Hr Dept"
print(tuple5)

#tuple unpacking is also possible
empid, empname, empsal, empdept = tuple5
print(empid)
print(empname)
print(empsal)
print(empdept)

print(type(tuple5))





#accessing tuple elements
tuple1 = ('w','e','l','c','o','m','e')
print(tuple1)
print(tuple1[1])
print(tuple1[3])
print(tuple1[5])

# nested tuple
nest_tuple2 = ("points",(1, 2,3), [7,8,6])
print(nest_tuple2)
print(nest_tuple2[0][3])
print(nest_tuple2[1][2])
print(nest_tuple2[2][2])

#slicing tuple constants
tuple1 = ('w','e','l','c','o','m','e')
print(tuple1[1:3])

print(tuple1[:-3])

print(tuple1[3:])

print(tuple1[:])

#tuple elements are immutable
tuple1 = ('w','e','l','c','o','m','e')
print (tuple1)
#tuple1[2] = 'x' #error

# tuples can be reassigned
tuple1 = ('g','o','o','d','b','y','e')
print (tuple1)

#concatenation of tuples
tuple2 = ('w','e','l')
tuple3 = ('c','o','m','e')
print(tuple2)

# deletion operation an a tuple
tuple4 = ('w','e','l','c','o','m','e')

#as immutable so elements can not be deleted
# del tupl4[2]

#but can delete entire tuple
del tuple4


# tuple methods

tuple5 = ('w','e','l','c','o','m','e')
print(tuple5.count('e'))
print(tuple5.index('c'))


#tuple operations 
tuple6 = ('w','e','l','c','o','m','e')

#membership
print('c' in tuple6)
print('c' not in tuple6)
print('a' in tuple6)
print('a' not in tuple6)

#iteration through tuple elements 
tuple6 = ('w','e','l','c','o','m','e')
for letters in tuple6:
    print("letter is ->", letters)

#built-in functions with tuples
tuple7 = (22,33,55,44,77,66,11)
print(tuple7)

print(max(tuple7))
print(min(tuple7))
sorted_tuple = sorted(tuple7)
print(sorted_tuple)
print(tuple7)
print(len(tuple7))











# lecture 8: python sets

#Creating a sets
#set of integers
my_set1 = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
print(my_set1)

#set of mixed datatypes
my_set2 = {101, "Agnibha",(21,2,1994)}
print(my_set2)

#duplicate values are not allowed
my_set3 = {11,22,44,33,22}
print(my_set3)


# set connot have mutable items
# my_set4 = {1, 2, [3,4,5]} 

# we can make set from a list
my_set5 = set([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(my_set5)
print(type(my_set5))

# we can make list from a set
my_list1 = list({11,22,44,33})
print(my_list1)
print(type(my_list1))

#operations on sets 
my_set1 = {11,33,44,66,55}
print(my_set1)

# 'set' object does not support indexing

# my_set1[0]

# add an element
my_set1.add(22)
print(my_set1)

#add multiple elements
my_set1.update([22,33,44])
print(my_set1)


# add list and set
my_set1.update([22,33,44], {55,66,77})
print(my_set1)


#remove and discard
#initialize my_set
my_set1 = {1, 2, 3, 4, 5}
print(my_set1)

#discart an element which is not present, no error
my_set1.discard(4)
print(my_set1)

#remove an element which is not present, error raised
my_set1.remove(1)
print(my_set1)

#discard an element which is present
my_set1.discard(3)
print(my_set1)


#set operations - union 
myset1 = {0, 1, 2, 3, 4}
myset2 = {4, 5, 6, 7, 8}
print(myset1 | myset2)

#use / operator
print(myset1 & myset2)
print(myset1 ^ myset2)

#SET OPERATIONS and intersection
myset1 = {0, 1, 2, 3, 4}
myset2 = {4, 5, 6, 7, 8}
print(myset1)
print(myset2)

# set operations - symetric difference
myset1 = {0, 1, 2, 3, 4}
myset2 = {4, 5, 6, 7, 8}
print(myset1 - myset2)

# use ^ operator for symetric diference
print(myset1 ^ myset2)
print(myset1.symmetric_difference(myset2))


#set membership 
myset1 = {0,1,2,3,4,5}
print(2 in myset1)
print(2 not in myset1)
print(6 in myset1)
print(6 not in myset1)

#iterating through a set
for letter in set("welcome"):
    print(letter)

# built-in functions with sets
myset1 = {0,1,2,3,4,5}
print(len(myset1))
print(max(myset1))
print(min(myset1))
print(sum(myset1))
print(sorted(myset1))

# python frozenset
#Fronzenset is a new class that has the characteristics
# of a set, but its elements cannot be changed once assined.
# while tuples are immutable lists, frozensets are immutable sets 
# initialize A and B
myset1 = frozenset([1, 2, 3, 4, 5, 6, 7, 8, 9])
myset2 = frozenset([1, 2, 3])
print(myset1)
print(myset2)
print(myset1.union(myset2))
print(myset1.intersection(myset2))
print(myset1.difference(myset2))
print(myset1.symmetric_difference(myset2))
#myset1.add(10)




# lecture 9-Python Different Modules

#importing module as well as renaming it.
import math as m

print("The value of pi is", m.pi)

# Usage of from
from math import pi
print("The value of pi is", pi)

#import all names from the standard module math
from math import *
print("The value of pi is", pi)






# lecture 10: Python Directory And File management

import os
print(os.getcwd())   #Returns the present working directory
print(os.getcwdb())  #Returns the present working directory as a byte object 

os.chdir('C:/Users/krishna/Desktop') #use to change directory
print(os.getcwd())   #Returns the present working directory
print(os.listdir())  #Returns a list containing the names of the entries in the directory given by path
os.mkdir('newfolder')

#used to make a new directory
os.mkdir('krishna')

#used to rename a directory
os.rename('krishna', 'krishna1')

#removing a file and directory
os.remove('newfile.txt') #use to remove a file
os.rmdir('newfolder') #use to remove a directory
os.rmdir('krishna1')
os.chdir('C:/Users/krishna/Desktop')

