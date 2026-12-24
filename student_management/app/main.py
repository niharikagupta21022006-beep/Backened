from app.models import Student
from app.services import add_student
from app.services import students
from app.services import get_all_students
from app.services import get_student_by_roll_number

student1 = Student("Aman",101,85)
student2 = Student("Rahul",102,90)
add_student(student1)
add_student(student2)
all_students = get_all_students()

student = get_student_by_roll_number(102)

if student != None:
    print(student.name)

else:
    print("Student not found")
    


    


