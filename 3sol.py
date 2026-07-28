score = input("enter score: ")
score = int(score)
if score>=101:
    print("verified your grade ")
    exit()

if 100>=score and 90<=score:
    print("grade A")

elif 89>=score and 80<=score:
    print("grade B")

elif 79>=score and 70<=score:
    print("grade C")

elif 69>=score and 60<=score:
    print("grade D")
else:
    print(" FAIL")