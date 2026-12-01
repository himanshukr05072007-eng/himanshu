class A:
    def math(self):
        print("math")

class B(A):
    def physics(self):
        print("physics")

class C(A):
    def chemistry(self):
        print("chemistry")

class D(B,C):
    def computer(self):
        print("computer")


s = D()

s.math()
s.physics()
s.chemistry()
s.computer()