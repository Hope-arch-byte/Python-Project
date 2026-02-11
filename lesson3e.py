number=float(input("enter number  "))

if number%3==0 and number%5==0:
    print("fizzbuzz")

elif number%3==0:
    print("fizz")  

elif number%5==0:
    print("buzz")

else:
    print("not divisible by 3 & 5")

