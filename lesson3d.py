#  logical operators
5
marks=float(input("enter your marks"))

if marks==0 and marks<=20:
    print("Failed")

elif marks>=21 and marks<=40:
    print("Below Average")

elif marks>=41 and marks<=50:
    print("Above Average")

elif marks>=51 and marks <=70:
    print("passed")

elif marks>=71 and marks <=100:
    print("Excellent")

else:
    print("inavlid marks")



