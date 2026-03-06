# Lecture 21 : Python Multiple Inheritance

#multiple Inheritance
class base1:
    pass
class base2:
    pass
class MultiDerived(base1, base2):
    pass

#Multiple Inheritance
class Base1:
    def  funcBase1(self):
        print("funcBase1() is executing...")

class Base2:
    def funcBase2(self):
        print("funcBase2() is executing...")

class Base3:
    def funcBase3(self):
        print("funcBase3() is executing...")

class MultiDerived(Base1, Base2, Base3):
    def funcMultiDerived(self):
        print("funcMultiDerived() is executing...")

md1 = MultiDerived()
md1.funcBase1()
md1.funcBase2()
md1.funcBase3()
md1.funcMultiDerived()


#Lecture : 22 : Python Function Arguments

def findMax(a, b):
    if a > b:
        return a
    else:
        return b

print ("Max number between 10 and 20 is ",findMax(10, 20))
print ("Max number between 100 and 200 is ",findMax(100, 200))

def hello(name, msg = ", how are you"):
    print("Hello", name, msg)

hello("Krishna",", have a nice day")
hello("Krishna")

def sumAll(*args):
    sum = 0
    for i in args:
        sum += i

    return sum

print("Sum of all the integers is :",sumAll(1, 2, 3, 4, 5))

def defaultArg(a,b,c):
    print("a:",a,"b:",b,"c:",c)

defaultArg(1,2,3)
defaultArg(10,20,30)
defaultArg(1,2,c=3)
defaultArg(a=1,b=2,c=3)

# Lecture : 23 : Python Functions.

def Hello1():
    print("Hello1() function is executing...")
def Hello2():
    print("Hello2() function is executing...")
    return "Hello! i love python programming..."
def Hello3():
    print("Hello3() function is executing...")

Hello1()
Hello2()
Hello3()
print(Hello2())

def myAddition(x,y):
    print("myAddition() function is executing...")
    return (x + y)

def mySubtraction(x,y):
    print("mySubtraction() function is executing...")
    return (x - y)
def myMultiplication(x,y):
    print("myMultiplication() function is executing...")
    return (x * y)
def myDivision(x,y):
    print("myDivision() function is executing...")
    return (x / y)
def myModulo(x,y):
    print("myModulo() function is executing...")
    return (x % y)
def myMenu():
    print("Main Menu...")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulo")
    ch = int(input("Enter your choice: "))
    return ch
def myCalculator():
    while True:
        ch = myMenu()
        if ch == 1:
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print("Sum of",num1,"and",num2,"is",myAddition(num1, num2))
        elif ch == 2:
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print("Difference of",num1,"and",num2,"is",mySubtraction(num1, num2))
        elif ch == 3:
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print("Product of",num1,"and",num2,"is",myMultiplication(num1, num2))
        elif ch == 4:
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print("Quotient of",num1,"and",num2,"is",myDivision(num1, num2))
        elif ch == 5:
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print("Remainder of",num1,"and",num2,"is",myModulo(num1, num2))
        else:
            print("Invalid choice...")
        break
    print("Thank you for using my calculator...")
    myCalculator()


#LECTURE 24 : Python break Statement
# import random as r

# rand_num = r.randrange(1, 20)
# print("Number to be guessed...")

# while True:
#     num = int(input("Enter a number: "))

#     if num == rand_num:
#         print("🎉 Congratulations! You guessed the correct number.")
#         break
#     elif num > rand_num:
#         print("⬆️ Your guess is more than the number.")
#     else:
#         print("⬇️ Your guess is less than the number.")


#lecture 25 : Python continue Statement
# program to print only the even numbers from 1 to 19 using continue

for i in range(1,20):
    if i % 2 != 0:
        continue
    print(i)
    i += 1
    print("Loop is executing...")

#LECTRURE 26: Python Errors And Exceptions

try:
    """ the code which can give rise to exception is written inside try block """
    print("Code inside try block")
except:
    """ the code which is executed when exception occurs is written inside except block """
    print("Code inside except block")
finally:
    """ the code which is executed at last whether exception occurs or not is written inside finally block """
    print("Code inside finally block")

#Catching specific exeption
try:
    """ the code which can give rise to exception is written inside try block """
    print("Code inside try block")
    x = 1 / 0
except ZeroDivisionError:
    """ the code which is executed when exception occurs is written inside except block """
    print("Code inside except block")
finally:
    """ the code which is executed at last whether exception occurs or not is written inside finally block """
    print("Code inside finally block")

#exeptions can be raised also

try:
    """ the code which can give rise to exception is written inside try block """
    print("Code inside try block")
    x = 1 / 0
except ZeroDivisionError:
    """ the code which is executed when exception occurs is written inside except block """
    print("Code inside except block")
finally:
    """ the code which is executed at last whether exception occurs or not is written inside finally block """
    print("Code inside finally block")

#LECTURE 27: Python Try, Except And Finally

#Catching specific exeption
try:
    a = 100
    b = 20
    c = a / b
except ZeroDivisionError:
    print("Code inside except block")



#LECTURE 28: Python User Defined Exception
class VoterEligibilityError(Exception):
    """ This is user defined exception """
    def __int__(self):
        super()

try:
    age = 12
    if age < 18:
        raise VoterEligibilityError
except VoterEligibilityError:
    print("Code inside except block")
else:
    print("Code inside else block")
finally:
    print("Code inside finally block")


#Lecture 29: Python OOP Approach

#Creating Class and Object in Python
class myBird:
   
    def __init__(self):
       print("myBird class constructor is executing...")
    def whatType(self):
        print("I am a bird")
    def where(self):
        print("I live in India")

class myParrot:
    #class Attribute 
    species = "bird"

    #instance Attribute
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def canSing(self, song):
        return "{} sings {}".format(self.name, song)


#myParrot class inheriting the attributes from the myBird class
class myPenguin(myBird):
    def __init__(self):
        # call super() function 
        super().__init__()
        print("myPenguin class constructor is executing...")

    def whoisThis(self):
        print("I am a penguin")
    def canRun(self):
        print("I can run")

#instantiating the myParrot class
mp1 = myParrot("Kesari", 10)
mp2 = myParrot("gunja", 10)

#access the class attribute
print("myParrot class species attribute:",myParrot.species)
print("myParrot class name attribute:",mp1.name)
print("myParrot class age attribute:",mp1.age)
print("myParrot class canSing() method:",mp1.canSing("Happy"))


#data Encapsulation
class personalComputer:
    def __init__(self):
        self.maxComputerPrice = 20000

    def mySell(self):
        print("Selling Price: {}".format(self.maxComputerPrice))
    def setMaxComputerPrice(self, price):
        self.maxComputerPrice = price

pc = personalComputer()
pc.mySell()

#change the price 
pc.setMaxComputerPrice(25000)
pc.mySell()

#using setter function 
pc.setMaxComputerPrice(30000)
pc.mySell()


#Lecture 30: Python Nested Dictionary Implementation
people = {1: {'Name': 'John', 'Age': '27', 'gender': 'Male'},
          2: {'Name': 'Marie', 'Age': '22', 'gender': 'Female'},
          3: {'Name': 'Mike', 'Age': '32', 'gender': 'Male'},
          4: {'Name': 'Sara', 'Age': '29', 'gender': 'Female'}}
for key, value in people.items():
    print(key, "=>", value)

    for key, value in value.items():
        print(key, "=>", value)

print(people[1]['Name'])
print(people[2]['Age'])
print(people[3]['gender'])

#Adding elements in dictionary
people[5] = {'Name': 'David', 'Age': '31', 'gender': 'Male'}
print(people[5]['Name'])
print(people[5]['Age'])
print(people[5]['gender'])

#added Dictionary to a nested dictionary
people[6] = {'Name': 'David', 'Age': '31', 'gender': 'Male'}
print(people[6]['Name'])
print(people[6]['Age'])
print(people[6]['gender'])

#Deleting elements from a dictionary
del people[1]
print(people)
del people[2]
print(people)
del people[3]
print(people)
del people[4]
print(people)
del people[5]
print(people)
del people[6]
print(people)

#iterating through a nested dictionary
# iterating through a nested dictionary
for p_id, p_info in people.items():
    print("\nPerson ID:", p_id)

    for key in p_info:
        print(key, "=>", p_info[key])








