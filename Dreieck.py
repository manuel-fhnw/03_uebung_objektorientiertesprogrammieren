import Figur


class Dreieck(Figur):
    def __init__(self, p1, p2, p3):
        super().__init__("Dreieck")
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def umfang(self):
        return round(
            self.p1.distance(self.p2)
            + self.p2.distance(self.p3)
            + self.p3.distance(self.p1),
            2,
        )

    def __str__(self):
        return f"Dreieck {self.p1.x, self.p1.y} - {self.p2.x, self.p2.y} - {self.p3.x, self.p3.y}"
