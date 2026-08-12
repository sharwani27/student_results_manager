
student={}
while True:
    print("\n-----STUDENT MANAGER APP-----")
    print("1.Add student")
    print("2.View Student")
    print("3.Check Balance")
    print("4.Exit")

    choice=input("Enter your choice: ")

    if choice=="1":
        name=input("enter Student name:")
        marks=int(input("Enter marks: "))
        student[name]=marks
        print(f"{name} Successfully added!!")

    elif choice=="2":
        if not student:
            print("No student found!!")
        else:
            for name,marks in student.items():
                print(name,":",marks)
    elif choice=="3":
        name=input("Enter student name: ")
        if name in student:
            marks=student[name]
            if marks>=40:
                print("PASS")
            else:
                print("FAIL")
        else: 
            print("Student Not found!!")
    elif choice=="4":
        print("Exiting.....")
        break
    else:
        print("Invalid Input")

            