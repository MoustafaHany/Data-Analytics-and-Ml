class students:
    
    Sunject_List=['Html','Css','Flutter']
    System_Users=0

    def __init__(self,ID,F_Name,L_Name,Subject,Score):
        self.ID=ID
        self.F_Name=F_Name
        self.L_Name=L_Name
        self.Subject=Subject
        self.Score=Score
        students.System_Users=students.System_Users+1
    
    def Full_Name(self):
        return f" Hello {self.F_Name} {self.L_Name}"
    
    def Grade(self):
        if self.Score>=85:
            return "A : Excellent"
        elif self.Score>=75:
            return 'B : Very Good'
        elif self.Score>=65:
            return 'C : Good'
        elif self.Score>=60:
            return 'D : Pass'
        else:
            return 'F : Fail'
        
    def Named(self):
        if self.Subject in students.Sunject_List:
            return "Reject To Add This Subject "
        else :
            return "Approve To Add This Subject"
    @staticmethod
    def Hello():
        print('Hello ,Welcome To My Program')

    
print(students.System_Users)
student1=students(1234,"Ahmed","Ali","Python",70.657)
student2=students(5678,"Sara","Mohamed","Java",90)
student3=students(4321,'Mohammed','Adel','Html',67)
student4=students(5432,'Ali','Adel','Javascript',55)
print(students.System_Users)






