class Father:
    def __init__(self,Name,Age,Number):
        self.Name=Name
        self.Age=Age
        self.Number=Number
    def info(self):
        print(self.__class__.__name__)
        print(f"Name is : {self.Name}")
        print(f"Name is : {self.Age}")
        print(f"Name is : {self.Number}")
        if hasattr(self,"Edu"):
            print(f"Education is : {self.Edu}")
        else:
            print(f"Education is : No")
    def desc(self):
        print(self.__class__)
        print(self.__class__.__name__)
        print(self.__dict__)
    def Eat(self):
        print(f'{self.Name} Can Eat')
    def Walk(self):
        print(f'{self.Name} Can Walk')
        
class Child(Father):
    def __init__(self, Name, Age, Number,Edu):
        super().__init__(Name, Age, Number)
        self.Edu=Edu
    def Speak(self):
        print("Child Can Speak")
        
        
Father1=Father("Hany",48,2)
Child1=Child("Mostafa",23,0,'Graduate')
Father1.info()
Father1.Eat()
Father1.Walk()
Father1.desc()
print('*'*30)
Child1.info()
Child1.Speak()
Child1.Eat()
Child1.Walk()
Child1.desc()


        
        