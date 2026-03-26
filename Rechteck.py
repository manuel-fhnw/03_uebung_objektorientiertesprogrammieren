import Figur


class Rechteck(Figur):
    def __init__(self, p1, p2):
        super().__init__("Rechteck")
        self.p1 = p1
        self.p2 = p2

    def umfang(self):
        return round(2 * abs(self.p1.x - self.p2.x) + 2 * abs(self.p1.y - self.p2.y), 2)

    def __str__(self):
        return f"Rechteck {self.p1.x, self.p1.y} - {self.p2.x, self.p2.y}"
