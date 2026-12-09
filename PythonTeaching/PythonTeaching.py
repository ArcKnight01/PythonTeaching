#Python Application Code
#CREATED BY AIDAN CARRIER 
#11/18/2020
#For use for the Bucs Robotics Club teaching event(s)
#Special thanks to Alex Marek for help on python class constructors

#Python Tutorial:

#What is Python?
#Python is an object oriented programming language...

#variables:
#a variable stores a value

myString = "Nik is bumpy!!!!"
print(myString)
print("Hello World, I'm Nik")

#data types:

#integers
exampleInteger = 3

#floats, doubles
exampleFloat = 3.0043
exampleDouble = 2.50
double = 2 #2.00

#chars
exampleChar = 'a'

#strings 
exampleString = "this is a string"

#booleans (True or False) CAP SENSITIVE!!!
exampleBool = False

#print statement:
print("hello world!" + exampleString) #prints to console / terminal

#operators
a = 1
b = 2

#addition (+) -- adds the two terms
c = a + b   #this will give c a value of 3
print(c)    #print value of variable c to console

#subtraction (-) -- subracts the second term from first term
c = a - b
print(c)

#multiplication (*) -- gives the product of the two terms
c = a * b
print(c)

#division (/) -- gives the quotient (not including the remainer)
c = int(a / b)
c = a/b # float ==> 0.5
print(c)

#modulus (%) -- gives the remainder
c = a % b #this would give a value of 1
print(c)

#functions/methods

#in Python, functions are defined using the initializer 'def'

def myFunction (parameter): #the parameters (optional) are elements used in the function when called
    print("this number is ", parameter) #you can add values of variables to prints after strings like this.
    return #ended with a return statement

def differentFunc():
    functionOutput = 33
    return functionOutput #returned value as a function

def GuyWentShopping(name):
    
    print(name + " is cool.")
    print(name +" went shopping")
    return
conditionloop = 0
while(conditionloop < 5):
    GuyWentShopping("Xander")
    conditionloop += 1

p1name = "Xander"
p1hp = 100
p1alivestat = True
GuyWentShopping(p1name)
print(p1hp)
print(p1alivestat)

p2name = "Tyler"
p2hp = 100
p2alivestat = True
GuyWentShopping(p2name)
print(p2hp)
print(p2alivestat)

GuyWentShopping("Tyler")

class Player:
    'this is a class that defines the player'
    name = ""
    hp = 100
    alivestat = False

    #constructor
    def __init__ (self, _name, _hp, _alivestat):
        name = _name
        hp = _hp
        alivestat = _alivestat
    
    def allFunctions (self):
        GuyWentShopping(self.name)
        print(self.hp)
        print(self.alivestat)
        return

player1 = Player("Xander", 50, True)
player2 = Player("Tyler", 100, False)

player1.allFunctions()

player2.allFunctions()




#calling the function:
myFunction(c)
myFunction('nonexistant')
c = differentFunc()
myFunction(c)

#Arrays
myArray = ["a", "b", "c"]
print(myArray[0])

#Loops:

#while loop
iteration = 0
while(iteration < 3):
    print(myArray[iteration])
    iteration += 1

#for (each) loops
for element in myArray:
    print(element)

#Conditionals:

#if-else statements
condition = 0
if condition == 1:
    print("Yo!")
elif (condition > 1) & (condition <= 3):
    print("Woohoo both of conditions true")
elif condition == 4 or condition == 6:
    print("one of the conditions is true")
else:
    print("boohoo")

#Classes
class MyClass:
    'a class descriptor goes here'

    #class variables
    variableInClass = False
    otherVariableInClass = "im a string variable in the class"
    
    #constructor
    def __init__(self, parameters):
        self.parameters = parameters

    #methods in class
    def functionInClass(self):
        print("woo!", self.parameters)
        return
    def anotherFunc(self): #functions dont need a return statement necessarily, expecially if one line.
        print(self.otherVariableInClass)

#class objects
thisClass = MyClass("yay")

#getting a value in class:
print(thisClass.variableInClass)

#calling a function in class
thisClass.functionInClass()
    