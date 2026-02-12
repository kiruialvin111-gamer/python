#  Gross salary

gross_Salary=50000

if gross_Salary <5999:
    print("monthlycontribution.150.00")

elif gross_Salary >=6000 and gross_Salary <=7999:
    print("monthlycontribution.300.00")

elif gross_Salary >=8000 and gross_Salary <=11999:
    print("monthlycontribution.400.00")

elif gross_Salary >=12000 and gross_Salary <=14999:
    print("monthlycontribution.500.00")

elif gross_Salary >=15000 and gross_Salary <=19999:
    print("monthlycontribution.600.00")

elif gross_Salary >=20000 and gross_Salary <=24999:
    print("monthlycontribution.750.00")

elif gross_Salary >=25000 and gross_Salary <=29999:
    print("monthlycontribution.850.00")

elif gross_Salary >=30000 and gross_Salary <=49999:
    print("monthlycontribution.1000.00")

elif gross_Salary >=50000 and gross_Salary <=99999:
    print("monthlycontribution.1500.00")

elif gross_Salary==100000:
    print("monthlycontribution 2000.00" )

else:
    print("Did not contribute")




