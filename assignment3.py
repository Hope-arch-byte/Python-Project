# GrossSalary=109000
GrossSalary=float(input("Enter gross salary  "))

if GrossSalary<5999:
    print("Monthly contribution is ksh 150")

elif GrossSalary>=6000 and GrossSalary<8000:
    print("Monthly contribution is ksh 300")

elif GrossSalary>=8000 and GrossSalary<12000:
    print("Monthly contribution is ksh 400")

elif GrossSalary>=12000 and GrossSalary<15000:
    print("Monthly contribution is ksh 500")    

elif GrossSalary>=15000 and GrossSalary<20000:
    print("Monthly contribution is ksh 600")    

elif GrossSalary>=20000 and GrossSalary<25000:
    print("Monthly contribution is ksh 750")    

elif GrossSalary>=25000 and GrossSalary<30000:
    print("Monthly contribution is ksh 850")    

elif GrossSalary>=30000 and GrossSalary<50000:
    print("Monthly contribution is ksh 1000")    

elif GrossSalary>=50000 and GrossSalary<100000:
    print("Monthly contribution is ksh 1500")    

elif GrossSalary>=100000:
    print("Monthly contribution is ksh 2000")

else:
    print("Cannot contribute")    

        
    

