'''
WORKFLOW

CHOICES:
1. Add student
2. View/Delete student
3. Check result
4.Exit

'''

student = {}   #empty dictionary



while True:
    print("\n-----Student Management System-----")

    choice = input("\nWhat you want to do...\n1.Add Student\n2.View Student\n3.Check Result\n4.Delete Student\n---To Exit Press 0---    ")

#Exit
    if choice == "0":
        break

#Add student
    elif choice == "1":
        name = input("Enter Student Name : ")
        total_marks = int(input("Enter Total Marks : "))
        student[name] = total_marks     #updating the dictionary
        print(f"---{name} successfully added---")

#View Student    
    elif choice == "2":
        #student = input("Enter student name : ")
        if not student:
            print("No student found...")
        else:    
            for name in student:
                print(name, ":", student[name])

#Check Result
    elif choice == "3":
        name = input("Enter student name : ")
        if name in student:
            if student[name] > 33 :
                print (f"{name} PASS")
            else:
                print(f"{name} FAIL")
        else:
            print("Student Not Found!")

#Delete Student
    elif choice == '4':
        name = input("Enter student name: ")
        if name in student:
            del student[name]
            print(f"{name} deleted successfully.")
        else:
            print(" Student not found!")
    
    else:
        print("Invalid Choice!")