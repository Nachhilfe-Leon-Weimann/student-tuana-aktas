class Building:
    def __init__(self, area: int, adress: str) -> None:
        self.area = area
        self.adress = adress

    def __le__(self, other):
        return self.area <= other.area

    def __add__(self, other):
        return Building(self.area + other.area, self.adress)


class House(Building):
    # Konstruktor
    def __init__(self, area: int, adress: str, num_rooms: int, price):
        super().__init__(area, adress)
        self.num_rooms = num_rooms
        self.price = price

    def display_info(self):
        print(f"Address: {self.adress}")
        print(f"Number of Rooms: {self.num_rooms}")
        print(f"Price: ${self.price}")

    def is_affordable(self, budget):
        return self.price <= budget


h = House(4, "123 Main St", 3, 250000)
h.display_info()
