age = input("enter person age: ")
age = int(age)
day="wednesday"

price =12 if age >=18 else 8
 
if day == "wednesday":
    price -=2 
print ("pay for movie ticket $",price)
