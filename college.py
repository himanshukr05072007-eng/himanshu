class person:
    def details(self):
        print("===========welcome in IES college of technology===================")
        print("==============let's do someting crazy=============")

class student(person):
    def details(self):
        super().details()

        name = input("enter your name")
        roll = input("enter rool number")

        print("\n-----------STUDNET DETAILS------------")
        print("name",name)
        print("roll no",roll)

    def study(self):
        print("student is studying")

class teacher(person):
    def details(self):
        super().details()

        name = input("enter teachers name")
        subject = input("enter a teachers subject")

        print("\n------------TEACHER DETAIS-----------")
        print("name",name)
        print("subject",subject)

        
        
        
    def teach(self):
            print("teacher is teaching")


#student object
s=student()
s.details()
s.study()

#teachers deatils
t=teacher()
t.details()


t.teach()
       