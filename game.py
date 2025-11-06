import random
from core.player import Player
from core.orc import Orc
from core.goblin import Goblin

class Game:

    def show_menu(self):
        choice = input(f"Select an action:\n"
                       f"1. botel\n"
                       f"2. exit")
        return choice

    def create_player(self):
        name = input("player name: ")
        player = Player(name)
        return player

    def choose_random_monster(self):
        monster_type = random.choice(["orc", "goblin"])
        if monster_type == "orc":
            monster = Orc("orc")
        else:
            monster = Goblin("golblin")

        return monster

    def roll_dice(self, sides):
        return random.randint(1, sides)

    def battle(self, player, monster):
        print("game RPG start !")
        player_roll = self.roll_dice(6) + player.speed
        monster_roll = self.roll_dice(6) + monster.speed

        if player_roll >= monster_roll:
            attacker = player
            attacked = monster
        else:
            attacker = monster
            attacked = player

        while player.hp > 0 and monster.hp > 0:
            print(f"{attacker.name} attacks  {attacked.name}")
            attack_roll = self.roll_dice(20) + attacker.speed

            if attack_roll > attacked.armor_rating:
                damage = self.roll_dice(6) + attacker.power

                if hasattr(attacker, "weapon"):
                    if attacker.weapon == "knife":
                        damage = int(damage * 0.5)

                    elif attacker.weapon == "sword":
                        damage = int(damage * 1)

                    elif attacker.weapon == "axe":
                        damage = int(damage * 1.5)
                    print(f"Damage caused {damage}")
                    attacked.hp -= damage
                else:
                    print("A missed hit")

            if attacked.hp <= 0:
                print(f"{attacked.name} is dade you won :)")
                break

            if isinstance(attacked, Goblin):
                if attacked.hp < 10:
                    chance = random.randint(1, 100)
                    if chance <= 30:
                        print(f"{attacked.name} escaped")
                        break

            attacker, defender = attacked, attacker

    def start(self):
        print("welcom to game RPG")
        choice = self.show_menu()
        while True:
            if choice == "1":
                player = self.create_player()
                monster = self.choose_random_monster()
                self.battle(player, monster)
            elif choice == "2":
                print("bay :|")
                break
            else:
                print("Invalid choice")

            player = self.create_player()
            player.speak()
            print(f"player: {player.name}")

            monster = self.choose_random_monster()
            monster.speak()

            self.battle(player, monster)




