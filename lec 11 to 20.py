# lec 11 python Dictionary

#Accessing value from Dictionary
from multiprocessing import Value
from traceback import print_tb


new_dict = {1:"Hello", 2:"Hi", 3:"Hey"}
print(new_dict)
print(new_dict[1])
print(new_dict.get(2))

#updating value
new_dict[1] = "Hello World"
print(new_dict)

# Adding value
new_dict[4] = "Hi World"
print(new_dict)

# Creating a new dictionary
squares = {1:1, 2:4, 3:9, 4:16, 5:25}
print(squares)

#remove a particular item
print(squares.pop(3))
print(squares)

#remove an arbitrary item
print(squares.popitem())
print(squares)

# delete a particular item
del squares[1]
print(squares)


# creating a new dictionary using Comprehension
# squares = {X: x*x for x in range(6)}
# print(squares)

#dictionary Membership test
squares = {1:1, 2:4, 3:9, 4:16, 5:25}
print(1 in squares)
print(2 not in squares)
# membership test for key only not value
print(49 in squares)


#iterating through a dictionary
squares = {1:1, 2:4, 3:9, 4:16, 5:25}
for i in squares:
    print(i, squares[i])
    print(i, squares.get(i))

#Using buil-in functions in a dictionary
squares = {1:1, 2:4, 3:9, 4:16, 5:25}
print(len(squares)) #prints the length of the dictionary
print(squares.values())
print(squares.keys())
print(squares.items())
print(sorted(squares)) #prints the dictionary in sorted order




#Lecture 12: Python Strings

#different ways to define a string in python
mystr1 = "Welcome"
print(mystr1)
mystr2 = 'Welcome'
print(mystr2)
mystr3 = """Welcome"""
print(mystr3)
mystr4 = '''Welcome'''
print(mystr4)
mystr5 = "Welcome to the world of python"
print(mystr5)

#triple quotes string can extend multiple lines 
mystr3 = """Welcome to the world of python"""
print(mystr3)


#accessing characters in a string
mystr = "Welcome"
print('mystr = ', mystr)
print('mystr[0] = ', mystr[0])
print('mystr[-1] = ', mystr[-1])
print('mystr[1:5] = ', mystr[1:5])
print('mystr[3:] = ', mystr[3:])
print('mystr[:5] = ', mystr[:5])

#strings are immutable
#but different strings can be assigned 

mystr = "Welcome"
print(mystr)

mystr = "Welcome to python"
print(mystr)

#concatenation of strings
str1 = "Welcome"
str2 = "to"
str3 = "python"
print(str1 + str2 + str3)

#using +
str1 = "Welcome"
str2 = "to"
str3 = "python"
print(str1 + " " + str2 + " " + str3)

# using *
str1 = "Welcome"
print(str1 * 3)

#iterating through a string
letter_count = 0
for letters in 'Hello world':
    if(letters == '1'):
        letter_count += 1
print(letter_count,'times 1 letter has been found')

#string membership 
print ('1' in "hello")
print ('1' not in "hello")
print ('b' in "hello")
print ('b' not in "hello")

#built-in functions in python
mystr = 'cold'

#using emumerate()
my_list_enumerate = list(enumerate(mystr))
print('my_list_enumerate(mystr) ',my_list_enumerate)

#using character count 
print ('len(mystr) = ', len(mystr))

#string formating using escape sequence 
#print("tell me "what's your name?")

#using triple quotes
print("tell me \"what's your name?\"")

#escaping single quotes
print('tell me \'what\'s your name?\'')

#escaping single quotes
print('tell me \'what\'s your name?\'')

#escaping double quotes
print("tell me \"what's your name?\"")

print("D:\\python\\python39\\python.exe")
print("this line is having a new line \ncharacter")
print("this line is having a tab \tcharacter")  
print("ABC  writen in \x41 character\x42\x43 (HEX) representation")

#format(Method)
#default (implicit) order
default_order = "{}, {} and {}".format('John','Bill','Sean')
print('default_order', default_order)

#order using positional argument
positional_order = "{1}, {0} and {2}".format('John','Bill','Sean')
print('positional_order', positional_order)

#order using keyword argument
keyword_order = "{s}, {b} and {j}".format(j='John',b='Bill',s='Sean')
print('keyword_order', keyword_order)


#formatting Numbers
print("Binary representation of {0} is {0:b}".format(12))

#formatting floats
print(f"Exponent representation:{0:e}".format(1566.345))

# round off
print("One third is {0:.3f}".format(1/3))


#string methods
print("gOOD moRNING tO aLl".lower())
print("gOOD moRNING tO aLl".upper())
print("gOOD moRNING tO aLl".find('tO'))
print("gOOD moRNING tO aLl".find('to'))
print("gOOD moRNING tO aLl".replace('tO','to'))
print("gOOD moRNING tO aLl".replace('all','everybody'))


# LECTURE 13: Python Data Type Conversion

#implicit Type Conversion
num_int = 123
num_float = 1.23

num_new = num_int + num_float
print("Value of num_new ",num_new)
print("Type of num_new ",type(num_new))

print("datatype of num_int ",type(num_int))
print("datatype of num_float ",type(num_float))

#Addition of string(higher) Data type and integer(lower) datatype 
num_int = 123
num_str = "456"
print("Type of num_int ",type(num_int))
print("Type of num_str ",type(num_str))
#Error: Implicit conversion will not work heare
#print(num_int+num_str)

# explicit Type Conversion
num_int = 123
num_flo = 1.23

num_new = num_int + num_flo

print("datatype of num_new ",type(num_new))
print("datatype of num_flo:",type(num_flo))

print("Value of num_new: ",num_new)
print("datatype of num_new:",type(num_new))

#Addition of string(higher) Data type and integer(lower) datatype
num_int = 123
num_str = "456"
print("Type of num_int ",type(num_int))
print("Type of num_str ",type(num_str))
print("Value of num_int + num_str: ", num_int + int(num_str))
print("Type of num_int + num_str: ", type(num_int + int(num_str)))

#Explicit type Conversion
num_int = 123
num_str = "456"

print("Data type of num_int: ", type(num_int))
print("Data type of num_str before type Casting: ", type(num_str))
num_str = float(num_str) #Converting string into float
print("Data type of num_str after type Casting: ", type(num_str))
print("Value of num_str after Casting: ", num_str)

num_str = int(num_str) #Converting string into int
print("Data type of num_str after type Casting: ", type(num_str))

num_sum = num_int + num_str
print("Sum of num_int + num_str: ", num_sum)
print("Type of num_sum: ", type(num_sum))


# Lecture 14:Python Numbers

value1 = 100
print(type(value1))
# print(type(value1,int))
# print(type(value1,float))
#print(type(value1,complex))
value2 = 100.24
print(type(value2))
#print(type(value2,int))
#print(type(value2,float))
#print(type(value2,complex))

value3 = 100+200j
print(type(value3))
#print(type(value3,int))
#print(type(value3,float))
#print(type(value3,complex))

print (0b1101)
print (0xab)
print (0o23)

print (10 + 33.4)

#type conversion
print(int(10.5))
print(float(10))
print(complex(10))
print(int(-20.99))


# Python decimal 
data1 = 0.1 + 0.2
print(data1)
data1 = 1.20 * 2.50
print(data1)
from decimal import Decimal as D
print(D('0.1') + D('0.2'))
print(D('1.20') * D('2.50'))




# #Python Functions
# from fraction import Fraction as F
# print (F(1,2) + F(1,2))
# print(F(1.5))
# print(F(5))

#Python math Module
import math
print(math.sqrt(16))
print(math.pi)
print(math.cos(10))
print(math.log(10))
print(math.log10(10))
print(math.log2(10))
print(math.ceil(10.1))
print(math.exp(10))
print(math.floor(10.99))
print(math.factorial(5))
print(math.fabs(-10.1))
print(math.sinh(10))
print(math.tanh(10))
print(math.pow(2,3))
print(math.sqrt(16))
print(abs(-12.34))

#Python random Module
import random
print('Random number -> ', random.randrange(5,15))
print('Random number -> ', random.randrange(5,15))
print('Random number -> ', random.randrange(5,15))
print('Random number -> ', random.randrange(5,15))

day = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
print('Random day -> ', random.choice(day))

print('Random day -> ', random.choice(day))
print (day)
random.shuffle(day)
print (day)

#print random element
print(random.random())



#LECTURE 15: Python Namespace and scope

#Name (also called identifier) is simply a name given to objects.

#We can get  the address (in RAM) of some object through the built-in id() function.
# Note:  You may get different value of id

a = 2
#Output: id(2)= 10919424
print('id(2) = ', id(2))

#Output: id(a) =  10919424
print('id(a) = ', id(a))

a = 2
#Output: id(a) = 10919456
print('id(a) = ', id(a))

a = a + 1
# Output: id(a) = 10919424
print('id(a) = ', id(a))

#Output: id(3) = 10919456
print('id(3) = ', id(3))

b = 2
#Output: id(2) = 10919456
print('id(2) = ', id(2))


#Scope
def outer_function():
    global a
    a = 5
    print(a)
    def inner_function():
        a = 10
        print('a =', a)

    inner_function()
    print('a =', a)

a = 10
print('a =', a)
outer_function()
print('a =', a)



# Lecture 16: Python global local nonlocal

#Global and local variables with Defferent name
x = "Global" # Global variable can be accesses from anywhere

def func1():
    global x
    y = "Local"
    x = x * 2
    print('x =', x)
    print('y =', y)

print("Global x = ", x)
func1()
print("Global x = ", x)


#Global and local variables with same name
a = 5

def func2():
    a = 10   #local variables are accessed from the block where it is defined only
    print('a =', a)

print("global a:", a)
func2()
print("global a:", a)

#creating and Using a Non-Local variable

def outer():
    x = "local"

    def inner():
        nonlocal x
        x = "nonlocal" # Nonlocal variable are used in nested function
        print("inner:", x)
    inner()
    print("outer:", x)
outer()


#Lecture 17: Python Global Keywords

def func1():
    x = 20

    def func2():
        global x #Global keyword is used to modify the global variable in a local scope
        x = 30 
        print("x = ", x)

    print("Before Calling funct2: ", x)
    print("Calling funct2 now ")
    func2()
    print("After Calling funct2: ", x)
func1()
print("X in main: ", x)


# Lecture 18: Python Iterators

#defining a list 
Our_List = [44, 77, 11, 33]

#get an iterator using iter() method
our_iter = iter(Our_List)

##iterate through it using next() method

#prints 44
print(next(our_iter))

#prints 77
print(next(our_iter))

## next(obj) is same as calling abj. __next__() method

#prints 11
print(our_iter.__next__())

#prints 33
print(our_iter.__next__())

#this will raise error, no items leftnext(our_iter)


# creating a custom iterator
class Pow_of_Two:
    '''Class to implement an iterator
    of powers of two'''

    def __init__(self, max = 0):
        self.max = max

    def __iter__(self):
        self.n = 0
        return self

    def __next__(self):
        if(self.n <= self.max):
            result = 2 ** self.n
            self.n += 1
            return result
        else:
            raise StopIteration

print(Pow_of_Two.__doc__)
a = Pow_of_Two(4)
i = iter(a)
print(next(i))
print(next(i))
print(next(i))

# Creating an infinite custom iterator
class Infinite_Iter:
    """Infinite iterator to return all odd numbers"""
    
    def __iter__(self):
        self.n = 1
        return self

    def __next__(self):
        num = self.n
        self.n += 2   # FIX: use self.n, not self.num
        return num

i = Infinite_Iter()
a = iter(i)

print(next(a))  # 1
print(next(a))  # 3
print(next(a))  # 5


#Lecture 19: Python Iterations Using for 

#Printing all the elements present in a set
a = [1,2,3,4,5]
for i in a:
    print(i)


#using range in for loop
for i in range(6,11):
    print(i)

#Using range for loop for printing the values present in the 
# tuple and using the else command in the for loop
b = (11,12,13,14,15)
for i in b:
    print(i)
else:
    print("printing Completed!")

#lecture 20: Python Innheritance and polymorphism
class myBird:

    def __int__ (self):
        print("myBird class constructor is executing...")

    def whatType(self):
        print("I am a bird")

    def canSwim(self):
        print("I can swim...")

#myPenguin class inheriting the attributes from the myBird class
class myPenguin(myBird):
    def __init__(self):
        # call super() function
        print("myPenguin class constructor is executing...")

    def whoisThis(self):
        print("I am a penguin")

    def canRun(self):
        print("I can run faster...")

#Accessing the child class's attributes(inheritance)

pg1 = myPenguin()
pg1.whatType() #define in myBird class
pg1.canSwim() #define in myBird class
pg1.whoisThis() #define in myPenguin class
pg1.canRun() #define in myPenguin class



#polymorphism
class MyParrot:
    def canfly(self):
        print("Parrot can fly")
    def canswim(self):
        print("Parrot can't swim")

class MyPenguin:
    def canfly(self):
        print("Penguin can't fly")
    def canswim(self):
        print("Penguin can swim")

def flying_test(bird):
    bird.canswim()

# common interface
def flying_bird_test(bird):
    bird.canswim()
    bird.canfly()

#instantiate objects
bird_parrot = MyParrot()
bird_penguin = MyPenguin()

#passing the object
flying_test(bird_parrot)
print()
flying_test(bird_penguin)
flying_bird_test(bird_parrot)
flying_bird_test(bird_penguin)
