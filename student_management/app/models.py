class Student:
    def __init__(self,name,roll_number,marks):
        self.name = name
        
        

        if marks < 0 or marks >100:
            raise ValueError("Invalid marks")

        else:
            self.marks = marks


        if roll_number <= 0 :
            raise ValueError("Invalid roll_no")

        else:
            self.roll_number = roll_number

    