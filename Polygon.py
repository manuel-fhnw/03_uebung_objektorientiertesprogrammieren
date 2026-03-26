import Figur


class Polygon(Figur):
    def __init__(self, points):
        super().__init__("Polygon")
        self.points = points

    def umfang(self):
        total = 0
        n = len(self.points)

        for i in range(n):
            p1 = self.points[i]
            p2 = self.points[(i + 1) % n]  # verbindet letzter Punkt → erster Punkt
            total += p1.distance(p2)

        return round(total, 2)

    def __str__(self):
        coords = ", ".join(f"({p.x}, {p.y})" for p in self.points)
        return f"Polygon {coords}"
