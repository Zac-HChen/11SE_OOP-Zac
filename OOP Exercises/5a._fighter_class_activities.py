#Learning Intentions
#1. Create a loop which simulates a fight and declares a winner
#2. Test the game 
#3. Implement the game with a private __health attribute

import random

class Fighter:
    def __init__(self,name, starting_health, weapon, shield):
        self.name = name
        self.health = starting_health
        self.weapon = weapon
        self.shield = shield

    def report(self):
        print(self.name+':'+' Health: '+str(self.health))
    

    def random_attack(self):
        attackpower = random.randint(self.weapon/2, self.weapon*2)
        print("Attack power:", attackpower)
        return attackpower


you = Fighter('You', 100, 60, 20)
troll = Fighter('Troll', 200, 30, 10)

you.report
print("You attack the troll.")
troll.health -= you.random_attack()
troll.report()