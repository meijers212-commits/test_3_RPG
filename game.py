import random
from core.player import Player
from core.orc import Orc
from core.goblin import Goblin

class Game:
    def start(self):
        print("welcome RPG game")
        while True:
            choice = self.show_menu()
            if choice == "1":
                player = self.create_player()
                monster = self.choose_random_monster()
                self.battle(player, monster)
            elif choice == "2":
                print("bay :|")
                break

    def show_menu(self):
        choice = input("choose an action:\n"
                       "1. battle\n"
                       "2. exit\n")
        return choice

    def create_player(self):
        name = input("enter player name: ")
        player = Player(name)
        player.speak()
        return player

    def choose_random_monster(self):
        monster_type = random.choice(["orc", "goblin"])
        if monster_type == "orc":
            monster = Orc("orc")
            monster.speak()
        else:
            monster = Goblin("goblin")
            monster.speak()
        return monster

    def roll_dice(self, sides):
        return random.randint(1, sides)

    def battle(self, player, monster):
        print(" game RPG begins")
        player_roll = self.roll_dice(6) + player.speed
        monster_roll = self.roll_dice(6) + monster.speed
        if player_roll >= monster_roll:
            attacker, defender = (player, monster)
        else:
            attacker, defender = (monster, player)

        while player.hp > 0 and monster.hp > 0:
            attacker.attack(defender, self.roll_dice)
            if defender.hp <= 0:
                print(f"{defender.name} has been defeated by {attacker.name}\n"
                      f"{attacker.name} won !")
                break
            attacker, defender = defender, attacker