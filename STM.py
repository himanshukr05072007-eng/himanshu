class person:
    def details(self):
        print("===========WELCOME IN IES COLLEGE OF TECHNOLOGY==================")

class student(person):
    def details(self):
        super().details()

        name = input("enter your name")
        roll = input("enter roll number")
        hindi = int(input("enter a no of hindi"))
        english =int(input("enter a no of english"))

        maths =int(input("enter a no of maths"))

        #calculate
        total = sum([hindi,english,maths])
        percentage = total/3

        status = "pass" if percentage >= 40 else "fail"

        if percentage >=90:
             grade = "A"
        elif percentage >=75:
             grade = "B"
        elif percentage >=60:
             grade = "c"
        else:
             grade = "fail"

        if percentage >=60:
             division = "first division"
        elif percentage >=45:
             division = "second division"
        else:
             division = "fail"

        print("===========WELCOME IN IES COLLEGE OF TECHNOLOGY==================")
        print("==============let's do someting crazy=============")

        print("\n-----------STUDNET DETAILS------------")
        print("name",name)
        print("roll no",roll)
        print("hindi",hindi)
        print("english",english)
        print("maths",maths)
        print("status",status)
        print("percentage",percentage)
        print("grade",grade)
        print("division",division)

    def study(self):
        print("SITTI is studying WITH HIMANSHU")

class teacher(person):
    def details(self):
        super().details()

        name = input("enter teachers name")
        subject = input("enter a teachers subject")

        print("\n------------TEACHER DETAIS-----------")
        print("name",name)
        print("subject",subject)

        
        
        
    def teach(self):
            print("HIMANSHU is teaching SITTI")


#student object
s=student()
s.details()
s.study()

#teachers deatils
t=teacher()
t.details()


t.teach()
       