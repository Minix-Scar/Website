class Employee:
    def __init__ (self, name, empID):
    self.empName = name
    self.empID = empID

    def empInfo(self):
        print(f"The name of emp is {self.empName} and ID is {self.empID}")

e1= Employee("Snape", 123)
e2 = Emplyee("Hagrid", 345)

e1.empInfo()
e2.empInfo()