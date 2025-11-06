import  random
class Goblin:
    __weapon_list = ["Knife", "sword", "axe"]
    def __init__(self, name: str, hp: int = 20, type: str = "goblin",weapon: int = 0):
        self.name = name
        self.hp = hp
        self.type = type
        self.weapon = Goblin.__weapon_list[random.randint(1,3)]
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = 1


    def speak(self):
        print(f"monster type {self.type}, monster name {self.name}")

    def attack(self):
        pass

    def run_away(self):
        pass

