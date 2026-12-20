class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def start(self):
        print("Car started")
        super().start()


c1 = Car()
c1.start()