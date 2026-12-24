students = []

def add_student(student):
    students.append(student)


def get_all_students():
    return students

def get_student_by_roll_number(roll_number):
    for student in students:
        if student.roll_number ==roll_number:
            return student

    else:
        return None
