import Figur
import math


class Kreis(Figur):
    def __init__(self, p1, radius):
        super().__init__("Kreis")
        self.p1 = p1
        self.radius = radius

    def umfang(self):
        return round((2 * self.radius) * math.pi, 2)

    def __str__(self):
        return f"Kreis M={self.p1.x, self.p1.y} r = {self.radius}"
