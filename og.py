class vehicle:

    def start(self):
              print("vehicle is start")

class car(vehicle):
       def start(self):
              print("car is start")

class bike(vehicle):

       def start(self):
              print("bike is start")
n = vehicle()
a = car()
b = bike()

n.start()
a.start()
b.start()