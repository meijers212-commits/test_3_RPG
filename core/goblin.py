import  random
class Goblin:
    def __init__(self, name):
        self.name = name
        self.type = "orc"
        self.hp = 50
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = 1
        self.weapon = random.choice(["knife", "sword", "axe"])


    def speak(self):
        print(f"monster type {self.type}, monster name {self.name}")

    def attack(self, target, roll_dice):
        attack_roll = roll_dice(20) + self.speed
        if attack_roll > target.armor_rating:
            base_damage = roll_dice(6) + self.power
            multiplier = 1
            if self.weapon == "knife":
                multiplier = 0.5
            if self.weapon == "sword":
                multiplier = 1
            if self.weapon == "axe":
                multiplier = 1.5
            damage = int(base_damage * multiplier)
            target.hp -= damage
            print(f"{self.name} attacks with a {self.weapon} and makes {damage} damage to {target.name}!")
        else:
            print(f"{self.name} misses {target.name}!")

    def run_away(self):
        pass

