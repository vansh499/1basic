year = input("enter year:")
year = int(year)

if (year % 400==0) or (year %4==0 and year %100 != 0):
    print(year,"is leap year")
else:
    print(year,"not a leap year")