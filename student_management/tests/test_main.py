import unittest
from app.models import Student
from app.services import add_student, students
from app.services import get_student_by_roll_number
from app.services import delete_student
from app.services import update_marks

class TestStudentManagement(unittest.TestCase):
    def test_add_student(self):
       students.clear()

       student = Student("Priya", 101, 90)
       add_student(student)

       self.assertEqual(len(students), 1)
       self.assertEqual(students[0].name, "Priya")


    def test_duplicate_roll_number(self):
        students.clear()

        student1 = Student("Priya", 101, 90)
        student2 = Student("Rahul", 101, 85)

        add_student(student1)

        with self.assertRaises(ValueError):
            add_student(student2)


    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            Student("Priya", 101, 150)

    def test_invalid_roll_number(self):
        with self.assertRaises(ValueError):
            Student("Priya", 0, 90)

    def test_search_student(self):
        students.clear()

        student = Student("Priya", 101, 90)
        add_student(student)

        result = get_student_by_roll_number(101)

        self.assertEqual(result.name, "Priya")
        self.assertEqual(result.roll_number, 101)


    def test_delete_student(self):
       students.clear()

       student = Student("Priya", 101, 90)
       add_student(student)

       result = delete_student(101)

       self.assertTrue(result)
       self.assertEqual(len(students), 0)


    def test_update_marks(self):
       students.clear()

       student = Student("Priya", 101, 90)
       add_student(student)

       result = update_marks(101, 95)   

       self.assertTrue(   result)
       self.assertEqual(students[0].marks, 95)


    def test_invalid_marks_update(self):
       students.clear()

       student = Student("Priya", 101, 90)
       add_student(student)

       with self.assertRaises(ValueError):
           update_marks(101, 150)

    