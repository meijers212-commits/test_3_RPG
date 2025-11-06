import random

class Player:
    def __init__(self, name : str):
        self.hp = 50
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

    def attack(self, target, roll_dice):
        attack_roll = roll_dice(20) + self.speed
        if attack_roll > target.armor_rating:
            base_damage = roll_dice(6) + self.power
            damage = int(base_damage)
            target.hp -= damage
            print(f"{self.name} attacks and makes {damage} damage to {target.name}.")
        else:
            print(f"{self.name} misses {target.name}.")
