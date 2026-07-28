trans =input("a distance of km should you go :")
trans = int(trans)

if trans<3:
    print(" >>>>>>>>>>>>   WALK ")
elif 3<= trans <=15:
    print(">>>>>>>>>>>>>>    BIKE")
else:
    print(" USING A CAR")