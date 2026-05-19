#Learning Intentions
#1. Create a defend method that helps you repel an attack
#2. Create a loop which simulates a fight and declares a winner
#3. Test the game 

import random

class Fighter: #Creates a fighter class, can have content to be defined within
    def __init__(self,name, starting_health, weapon, shield): #Defines the class 'Fighter' with four different variables
        self.name = name
        self.health = starting_health
        self.weapon = weapon
        self.shield = shield

    def report(self): #Defines a report for self and creates a interchangeable function
        print(self.name+':'+' Health: '+str(self.health)) #Prints out the self's health
    

    def random_attack(self): #Creates an attack power that has a random attack damage system
        attackpower = random.randint(int(self.weapon/2), int(self.weapon*2)) #Randomises the damage in a controlled range of half the base to twice the base damage of the weapon
        print("Attack power:", attackpower) #Prints out the damage dealt
        return attackpower
    
    def defend(self, attackpower):
        damage = attackpower - self.shield
        if damage > 0:
            self.health -= damage
            print("Damage:", damage)
        else:
            print("No Damage.")


you = Fighter('Terence', 100, 60, 20) #Player stats
troll = Fighter('Troll', 200, 30, 10) #Troll stats - CAN BE REUSED FOR OTHER ENEMIES

while troll.health > 0 and you.health > 0:
    if you.health > 0: #Runs the player's attack if they have above zero hp
        if troll.health > 0: #Checks if the troll is above zero hp to attack
            you.report #Runs the report function for the player
            print("You attack the troll.") #Prints out action done - in this case, it will be the player attacking the troll
            troll.health -= you.random_attack() #Processes the damage dealt to the troll
            if troll.health < 0: #Detects if the troll's health goes under zero
                troll.health = 0 #If the troll's health goes under zero, it is reinstated to zero to avoid confusion
            troll.report() #Runs the report function for the troll
            print("-------------------------------------------------------------------") #Divider
        else:
            break
    else:
        break
    if troll.health > 0: #Runs troll's attack if they have above zero hp
        if you.health > 0: #Checks if the player is above zero hp to attack
            troll.report #Runs the report function for the troll
            print("The troll attacks you.") #Prints out action done - in this case, it will be the player attacking the troll
            you.health -= troll.random_attack() #Processes the damage dealt to the player
            if you.health < 0: #Detects if the player's health goes under zero
                you.health = 0 #If the player's health goes under zero, it is reinstated to zero to avoid confusion
            you.report() #Runs the report function for the player
            print("-------------------------------------------------------------------")
        else:
            break
    else:
        break #Breaks the while loop if any of the characters get to zero health

if you.health > 0: #Detects if the player won the battle by health point
    print(you.name, "wins this battle!")
else: #Uses context to assume that the troll won the battle by health point
    print(troll.name, "wins this battle!")