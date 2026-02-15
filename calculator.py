class calculator:
    n = int(input("enter a number : "))

    def squer(self):
        print(f"The squer of {self.n} is {self.n*self.n}")

    def cueb(self):
        print(f"The cube of {self.n} is {self.n*self.n*self.n}")

    def cuberoot(self):
        print(f"the cube root of {self.n} is {self.n**1/2}")

squer = calculator()
squer.squer()

cueb = calculator()
cueb.cueb()

cuberoot = calculator()
cuberoot.cuberoot()