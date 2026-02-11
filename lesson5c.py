def voter():
    age=20
    if age>=18:
        print("can vote")
    else:
        print("cannot vote")
voter()

print("  ")

def divisibility():
    for number in range(50,100):
        if number%3==0 and number%5==0:
            print("fizzbuzz",number)
        elif number%3==0:
            print("fizz",number)
        elif number%5==0:
            print("buzz",number)    
        else:
            print("not divisible by both 3 & 5",number)    
divisibility()            

print ("  ")

def even():
    for number in range(100,120):
        if number%2==0:
            print(number)
even()            