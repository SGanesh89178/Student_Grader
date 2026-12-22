def convert_number(n):
    if n == 1:
        return 'First'
    elif n == 2:
        return 'Second'
    elif n == 3:
        return 'Third'
    else :
        return 'Fourth'


class Subject:
    def __init__(self , Course, Code , Max_Marks = 100):
        self.Code      = Code
        self.Course    = Course
        self.Max_Marks = Max_Marks
        
class Person:
    def __init__(self , Name  , Email):
        self.Name      = Name
        self.Email     = Email
        
    def get_Details(self):
        print(f"Persons Name :- {self.Name} ")
        
class Student (Person) :
    def __init__(self , Name , Roll_No , Email , Branch , Studying_Year):
        super().__init__( Name , Email)
        self.Roll_No       = Roll_No
        self.Branch        = Branch
        self.Studying_Year = Studying_Year
    
    def get_Details(self):
        print(f"Students Name is {self.Name} " ,  end = ',')
        print(f"Roll Number is {self.Roll_No} " , end = ',')
        print(f"Branch is {self.Branch}" ,        end = ',')
        print(f"Studying Year is {self.Studying_Year}" )
        
class Exam:
    def __init__(self , Exam_Way , Course, Code , Date , Target_Year):
        self.Exam_Way    = Exam_Way
        self.Course      = Course
        self.Code        = Code
        self.Date        = Date
        self.Target_Year = Target_Year
        
    def get_Details(self):
        print(f"Exam name is {self.Course} Conducted on {self.Date} for the {convert_number(self.Target_Year)} year students")
        
class Result:
    def __init__(self, Roll_No, Course_Code, Marks_Obtained, Max_Marks = 100):
        self.Roll_No         = Roll_No
        self.Course_Code     = Course_Code
        self.Max_Marks       = Max_Marks
        self._Marks_Obtained = None
        self.set_Marks(Marks_Obtained)

    def set_Marks(self, Marks):
        if Marks < 0:
            raise ValueError("Marks Cannot be Negative")
        elif Marks > self.Max_Marks:
            raise ValueError(f"Marks cannot exceed {self.Max_Marks}!")
        else:
            self._Marks_Obtained = Marks
            
    def get_Marks(self):
        return self._Marks_Obtained
    
    def get_Percentage(self):
        if self._Marks_Obtained != None :
            return (self._Marks_Obtained/self.Max_Marks)*100
            
