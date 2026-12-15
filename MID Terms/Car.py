class Car:

    def __init__(self, HP, model):
        self.HP = HP
        self.model = model

    def carInfo(self):
        print("The model of a car is", self.model, "The HP of car is",self.HP)

# Object Creation
b1 = Car(400, "BMW M3")
b2 = Car(350, "Tesla S")
b1.carInfo()
b2.carInfo()
print("The model of the car is,", b1.model)
print("The HP of car is", b1.HP)