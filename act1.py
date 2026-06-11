class Vehicle :
    def __init__ (self, n, ms,m ):
        self.n = n
        self.ms = ms
        self.m = m

class bus(Vehicle):
    pass
sb = bus("School Volvo" , 180 , 12)
print("Vehicle Name:",sb.n,"Speed:",sb.ms,"mileage:",sb.m)
