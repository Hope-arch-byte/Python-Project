# functions with parameters and arguments
def greet(name):
    print("Hi",name)
    print("Good morning",name,"Welocme to Modcom")
greet("Evelyn")    
greet("Caleb")

# functions to add two numbers
def add(num1,num2):
    sum=num1+num2
    print("The sum is",sum)
add(60,70)    
add(30,40)

def subtract(num1,num2):
    difference=num1-num2
    print("The difference is",difference)
subtract(80,70)

def multiply(num1,num2):
    product=num1*num2
    print("The product is",product)
multiply(80,70)

def divide(num1,num2):
    quotient=num1/num2
    print("The quotient is",quotient)
divide(90,80)

def modulus(num1,num2):
    remainder=num1/num2
    print("The remainder is",remainder)
modulus(90,80)

def floor_division(num1,num2):
    floor=num1//num2
    print("The floor_division is",floor)
floor_division(90,80)

def simple_interest(p,r,t):
    interest=p*r*t
    print("The simple_interest is",interest)
simple_interest(6000,5/100,3)

def triangle_area(b,h):
    area=b*h/2
    print("The area is",area)
triangle_area(70,240)

def bmi(m,h):
    bmi=m/h**h
    print("The bmi is",bmi)
bmi(70,1.7)
