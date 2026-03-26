class Figur:
    def __init__(self, name):
        self.name = name

    def umfang(self):
        return f"Der Umfang des {self.name} ist {self.umfang()}"

    def __str__(self):
        return self.name
