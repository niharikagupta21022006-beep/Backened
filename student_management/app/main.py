from app.models import Student
from app.services import add_student, delete_student
from app.services import students
from app.services import get_all_students
from app.services import get_student_by_roll_number
 
from app.services import update_marks
from app.services import save_students
from app.services import load_students

load_students()


while True:
    print("\n --- Student Management System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Marks")
    print("6. Exit")


    choice = input("Enter your choice :")
    if choice == "1":
       print("Add Student selected")

       
       try:
            name = input("Enter the name  :") 
            roll_number = int(input("Enter roll number:")) 
            marks = int(input("Enter marks :")) 

            student = Student(name,roll_number ,marks)
            add_student(student)
            print("Student added successfully") 

       except ValueError as e:
            print(f"Invalid input {e}")   

   

    elif choice == "2":
       print("View All Students selected")

       all_students = get_all_students()

       if all_students:
        for student in all_students:
            print(student.name)
            print(student.roll_number)
            print(student.marks)

       else:
        print("No student found")

    elif choice == "3":
       print("Search Student selected")

       try:
           roll_number = int(input("Enter roll number:"))

           student = get_student_by_roll_number(roll_number)

           if student:
                print("Student found!")
                print("Name:", student.name)
                print("Roll Number:", student.roll_number)
                print("Marks:", student.marks)

           else:
                print("No student found")

       except ValueError:
            print("Please enter a valid roll number")

    


    elif choice == "4":
       print("Delete Student selected")

       try:
           roll_number = int(input("Enter roll number:"))
           student = delete_student(roll_number)

           if student:
            print("Deleted")

           else:
                print("Not found")

        
       except ValueError:
            print("Valid Roll number required")


    elif choice == "5":
       print("Update Marks selected")

       try:
        roll_number = int(input("Enter roll number:"))
        new_marks = int(input("Enter marks:"))

        updated = update_marks(roll_number,new_marks)
        if updated:
            print("Success")

        else:
            print("Not success")

       except ValueError:
        print("Enter valid marks")


    

    
        



    elif choice == "6":
        save_students()
        print("Data saved successfully!")
        print("Exiting application...")
        break

    else:
        print("Invalid choice")




