class student:
    def __init__(self):
        self.name="himanshu"

        #public
        self._age=19
        #protected
        self.__marks=90

    #private
    def show_marks(self):
        return self.__marks


s=student()

print(s.name)
print(s._age)
print(s.show_marks())