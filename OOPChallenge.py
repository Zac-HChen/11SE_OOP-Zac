# import random, time #Imports the random and time function

# class Fighter: #Creates the class Fighter
#     def __init__(self,name, starting_health, weapon, shield): #Defines the factors and variables that make up the Fighter class
#         self.name = name
#         self.__health = starting_health
#         self.weapon = weapon
#         self.shield = shield
  
#     def report(self): #Function that prints out the character's name and health
#         print(self.name+':'+ ' Health: '+ str(self.__health))

#     def is_dead(self): #Forms a death function
#         if self.__health <= 0: #Detects whether a player's dead
#             return True
#         else:
#             return False

#     def random_attack(self): #Attack damage function
#         attack_power = random.randint(self.weapon/2, self.weapon*2) #Forms a random range for the damage dealt
#         print('Attack power:', attack_power) #Prints out the damage done
#         return attack_power

#     def skill_attack(self): #Skill-attack multiplier function
#         attack_power = random.randint(self.weapon/2, self.weapon*2) #Creates the random range damage 
#         target = random.randint(2,6) #Creates a random reaction time check
#         print('Hit enter in exactly',target,'seconds')
#         tic = time.time() #Begins a timer
#         input() #Detects player's reaction
#         toc = time.time() #Marks player's reaction time
#         time_taken = toc - tic #Lists player's reaction time
#         multiplier = 3 - abs(target-time_taken) #Begins the function to see if the player's reaction time was on time
#         if multiplier < 2: #If the player was off by too much, all damage is negated, forming a "miss"
#             multiplier = 0

#         print('Attack power:', attack_power) #Prints out attack damage
#         print('Multiplier:', multiplier) # Prints out attack multiplier
#         return attack_power*multiplier #Calculated new damage

#     def defend(self,attack_power): #Defines a simple shielding mechanic
#         damage = attack_power - self.shield #Formula is the damage dealt negated by shielf points
#         if damage >  0: #If the damage was more than zero, the damage is dealt to the character
#             self.__health -= damage
#             print('Damage:', damage) #Prints out how much damage was able to go across
#         else:
#             print('No damage') #Prints out that no damage was dealt whatsoever


# class Wizard(Fighter): #Creates the subclass for fighter, named wizard
#     def __init__(self,name, starting_health, weapon, shield,magic):
#         super().__init__(name, starting_health, weapon, shield) #super()... prevents the new init function to override its parent init function
#         self.magic = magic #Adds new variable to wizard to add onto fighter

#     def random_attack(self): #Same attack function, but adds the magic value to attack power
#         attack_power = random.randint(self.weapon/2, self.weapon*2)
#         print('Attack power:', attack_power)
#         return attack_power + self.magic



# you = Fighter('You',100,60,20) #List of stats for the player
# wiz = Wizard('The Grey Wizard',100,30,10,50) #List of stats for The Grey Wizard

# you.report() #Prints out both character's name and health
# wiz.report()

# while True: #Allows a combat sequence whilst the player is still alive
#     print('You attack the',wiz.name)
#     wiz.defend(you.skill_attack())
#     wiz.report()
#     time.sleep(2) #Pauses the game for 2 seconds
#     print('')
#     if wiz.is_dead(): #Checks if the wizard is dead
#         print('You win')
#         break
#     print(wiz.name,'attacks you . . .')
#     you.defend(wiz.random_attack())
#     you.report()
#     time.sleep(2)
#     if you.is_dead(): #Checks if the player is dead
#         print(wiz.name,'wins')
#         break
#     print('')


###*/*PLAN*\*
## IMPORTANT
#Form a stats system for the player with a round function and int function that caps at 100 total points
#Create a simple weapon list for the player's characters
#Create a number of status effects that can be applied to others or self-inflicted -- Both helpful and malicious
#Form a turn based combat that allows the player to pick their attack type
#Make a faint/revivable system -- derived from pokemon

## NOT AS IMPORTANT
# Create lore for the action

import random

## PLAYER INFORMATION SECTION
difficulty_multiplier = 0

class Fighter:
    def __init__(self,name, starting_health, weapon, shield):
        self.name = name
        self._health = starting_health
        self.weapon = weapon
        self.shield = shield

    ## PLAYER STATISTICS DEFINITIONS
    def stats(self,stats_point, strength, agility, intelligence, endurance):
        stats_point = 100
        self.strength_points = strength
        self.agility_points = agility
        self.intelligence_points = intelligence
        self.endurance_points = endurance
        if int(strength + agility + intelligence + endurance) > 100:
            print("You applied too many points! You went over by ", abs(int(stats_point - strength - agility - intelligence - endurance)), " points!")
            return
        if int(strength + agility + intelligence + endurance) < 100:
            print("You still have ", int(stats_point - strength - agility - intelligence - endurance), " points!")
            return
        if int(strength + agility + intelligence + endurance) == 100:
            print("You've applied the correct amount of stats!")

    def added_health(self):
        final_health = random.randint(self._health+(self.endurance_points/2,self.endurance_points*2)+(self.agility_points/2,self.agility_points*2))
        return final_health

    ## COMBAT FUNCTION
    def report(self):
        print(self.name+":"+" Health: "+str(self._health))

    def is_fainted(self): #Death function, checks if the player is dead/fainted
        if self._health <= 0:
            return True
        else:
            return False
        
    def normal_attack(self):
        attack_power = random.randint((self.weapon/2, self.weapon*2)+(self.strength_points*2)) #Forms a random range for the damage dealt and adds strength damage
        print('You dealt '+attack_power+" damage!") #Prints out the damage done
        return attack_power
    
    def special_attack(self): #Special attack function
        special_power = random.randint((self.weapon*1, self.weapon*3)+(self.strength_points*3))
        print('Your special attack dealt '+special_power+' damage!')
        return special_power
    
    def defend(self,attack_power): #Defines a simple shielding mechanic
        damage = attack_power - (self.shield+(self.endurance_points*3)) #Formula is the damage dealt negated by shielf points
        if damage >  0: #If the damage was more than zero, the damage is dealt to the character
            self.__health -= damage
            print('Damage:', damage) #Prints out how much damage was able to go across
        else:
            print('No damage') #Prints out that no damage was dealt whatsoever

    def heal(self):
        healing_potency = random.randint(self.weapon/4, self.weapon*3)
        print("You healed "+healing_potency+" health!")

    
## ENEMY INFORMATION SECTION
class Enemy: #defines the enemy as similar in terms of stats against the player
    def __init__(self,name, starting_health, weapon, shield):
        super().__init__(name, starting_health, weapon, shield) #"super()" prevents the enemy's definition from overriding the player's

    def normal_attack(self): #Same attack function, but adds the magic value to attack power
        attack_power = random.randint(self.weapon/2, self.weapon*2)
        print('Attack power:', attack_power)
        return attack_power
    
    def is_dead(self):
        if self._health <= 0:
            return True
        else:
            return False
        
def selected_health(difficulty_multiplier):
    return random.randint(150/2, 150*2)*(random.randint(difficulty_multiplier/2, difficulty_multiplier*2))

def random_attack(difficulty_multiplier):
    return random.randint(50/2, 50*2)*(random.randint(difficulty_multiplier/2, difficulty_multiplier*2))

def random_shield(difficulty_multiplier):
    return random.randint(60/2, 60*2)*(random.randint(difficulty_multiplier/2, difficulty_multiplier*2))
         
enemy_names = ["Orc Warrior", "Orc Fighter", "Dwarf Knight", "Dwarf Mercenary", "Assassin", "Skeleton Combatant", "Troll Lurker"]

## PLAYERS WEAPON SELECTION

## BASE STATS SECTION  
you = Fighter("You", added_health, selected_weapon, endured_shield)
enemy = Enemy(random.choice(enemy_names), selected_health(difficulty_multiplier), random_attack(difficulty_multiplier), random_shield(difficulty_multiplier))

## PLAYERS STATISTICS SELECTION

## PRE-COMBAT SECTION

## COMBAT SECTION



## POST-COMBAT REWARDS SECTION