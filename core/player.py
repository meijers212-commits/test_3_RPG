import random

class Player:
    def __init__(self, name : str, hp: int = 50):
        self.hp = hp
        self.name =name
        self.speed = random.randint(5,10)
        self.power = random.randint(5, 10)
        self.armor_rating = random.randint(5, 15)
        self.profession = "fighter"

        self.profession_choice = random.randint(1,2)
        if self.profession_choice == 1:
            self.profession = "fighter"
        else:
            self.profession = "cure"

    def speak(self):
        print(f"hi my name is {self.name} i em a {self.profession}")

    @staticmethod
    def attack(player, monster):
        player = player
        monster = monster
