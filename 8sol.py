password = input("enter your password: ")
password_len =len(password)


if len(password) < 6:
    str = "week"
    
elif len(password)<10:
    str ="strong"

elif len(password)>10:
    str ="strong"

    print("your password is: ",str)