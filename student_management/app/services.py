import json
from app.models import Student
students = []

def add_student(student):
    for existing_student in students:
        if existing_student.roll_number == student.roll_number:
            raise ValueError("Student with this roll  number already exists")

    students.append(student)






def get_all_students():
    return students

def get_student_by_roll_number(roll_number):
    for student in students:
        if student.roll_number ==roll_number:
            return student

    else:
        return None


def delete_student(roll_number):
    for student in students:
        if student.roll_number == roll_number:
            students.remove(student)
            return True

    return False

def update_marks(roll_number, new_marks):
    if new_marks < 0 or new_marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    for student in students:
        if student.roll_number == roll_number:
            student.marks = new_marks
            return True

    return False

def save_students():
    student_data = []
    for student in students:
        data = {
            "name": student.name,
            "roll_number":student.roll_number,
            "marks":student.marks
        }

        student_data.append(data)

    with open("students.json","w") as file:
        json.dump(student_data,file,indent = 4)

def load_students():
    try:
       with open("students.json","r") as file:
        student_data = json.load(file)

       for data in student_data:
        try:
           student = Student(
            data["name"],
            data["roll_number"],
            data["marks"]
           )

           students.append(student)
        except  KeyError:
            print("Invalid student record")

    except FileNotFoundError as e:
        print("File not found")
    except json.JSONDecodeError:
        print("Invalid JSON data")

    except KeyError:
        print("Invalid error")






