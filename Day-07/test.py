import sys

type = sys.argv[1]
typem = 10

if type == "t2.micro":
    print(" it will charge you 2 dollars per month")

elif type == "t2.meduim":
    print(" it will charge you 4 dollars per month")

elif type == "t2.xlarge":
    print(" it will charge you 8 dollars per month")

else:
    print("please provide a valid instance type")