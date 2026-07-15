student= {}

n = int(input("Enter the number of students: "))
for i in range(n):
    name = input("Enter student name: ")
     
    m1 =int(input("Enter marks for subject 1: "))
    m2 =int(input("Enter marks for subject 2: "))
    m3 =int(input("Enter marks for subject 3: "))
    student[name]= [m1,m2,m3]

    print("\n================STUDENT GREADE SHEET================\n")

    for name in student:
        mark = student[name]    

        avrage = sum(mark )/len(mark)
        highest = max(mark)
        lowest = min(mark)
        
        grade = ""
        if avrage >= 90:
            grade = "A"
        elif avrage >= 80:
            grade = "B"
        elif avrage >= 70:
            grade = "C"
        elif avrage >= 60:
            grade = "D"
        else:
            grade = "F" 
    

        print("Student Name: ", name)
        print("Subject Marks: ", mark)
        print("Average Marks: ", avrage)
        print("Highest Marks: ", highest)
        print("Lowest Marks: ", lowest)
        print("Grade: ", grade)
        print("\n")
