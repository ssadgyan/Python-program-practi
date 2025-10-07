class MCA:
    #public data 
    # x=23

    # def student(self):
    #     self.name="xyz"
    #     self.roll_no=123
    #     print(f"name is:{self.name},roll no. is {self.roll_no}")

    # x=23
    # _y=45
    # __z=65
    # def student(s):
    #     print(s.x)
    #     print(s._y)
    #     print(s.__z)       
    def __init__(self,name, rollno):
        self.name=name
        self.rollno=rollno

      
obj=MCA("saddu",101)
# obj.__init__()
print(f"The name is {obj.name}, the roll number is {obj.rollno}")
# print(obj)


