#  functions with parameters
# parameters are the values we pass inside the function definition
# inside the calling there are called===Argument


def greet(name):
    print("Hi",name)
    print("good morning",name)
    print("goodbye",name,"let's meet tomorrow")

greet("Joe")
greet("Alvin")
greet(" Alvin")
greet("william ")




def add(num1,num2):
    sum=num1+num2
    print("The sum is",sum)

add(80,40)
add(70,40)



def sub(num1,num2):
    sum=num1-num2
    print("The substartion is",sum)

sub(60,20)


def multiply(num1,num2):
    sum=num1*num2
    print("The product is",sum)

multiply(80,20)



def divide(num1,num2):
    sum=num1/num2
    print("The division is",sum)

divide(500,20)



def mod(num1,num2):
    sum=num1%num2
    print("The modulus is",sum)

mod(90,20)


def si(principal,rate,time):
    sum=principal*rate*time/100
    print("the principal is",sum)

si(2000,30/100,2)


def triangle(height,base):
    area=0.5*base*height
    print("The area is",area)
triangle(30,20*0.5)


def floordivision(num1,num2):
    sum=num1//num2
    print("The floordiv is",sum)

floordivision(70,30)

def square(num1,num2):
    sum=num1*num2*4
    print("The modulus is",sum)

square(20,20)

def bmi(height,weight):
    sum=weight/(height*height)
    print("The bmi is",sum)

bmi(height=100,weight=300)
