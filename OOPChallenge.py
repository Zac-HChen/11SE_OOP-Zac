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
difficulty_multiplier = 1 # Changes the enemy's health, damage, and shield depending on chance after every victorious battle

class Fighter: # Creates the base class that the player will be running off
    def __init__(self,name, base_health, weapon, shield):
        self.name = name
        self._health = base_health # Important component for later, used in 'added_health, which uses stats to form the player's health'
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

def calculate_player_health(base_health, endurance, agility):
    return base_health + random.randint(int(endurance/2), int(endurance*2)) + random.randint(int(agility/2), int(agility*2))

def calculate_player_shield(shield, endurance):
    return shield + random.randint(int(endurance/2), int(endurance*2))

    ## COMBAT FUNCTION
class Fighter:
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
    def __init__(self,name, base_health, weapon, shield):
        super().__init__(name, base_health, weapon, shield) #"super()" prevents the enemy's definition from overriding the player's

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

## WEAPONS LIST

class Weapon:
    def __init__(self,wname, wdamage, wspecial_damage, wlore):
        self.wname = wname
        self.wdamage = wdamage
        self.wspecial_damage = wspecial_damage
        self.wlore - wlore

Longsword = Weapon("Longsword", 30, 45, "Crafted by a human expert blacksmith, this blade was made for prolonged use, it's consistent and reliable. It is your best friend.")
Halberd = Weapon("Halberd", 40, 35, "This weapon is antique to non-combatants, its blade and spikes are incredible, but showy attacks seem to weaken it.")
Smallsword = Weapon("Smallsword", 20, 50, "The evolution of the rapier, considered worse in combat than its predecessor, though. Inflicts BLEEDING.")
Rapier = Weapon("Rapier", 28, 50, "The predecessor to the smallsword, with one of the better handguards as well as a good aesthetic style.")
DarkSpear = Weapon("Dark Spear", 70, 0, "Stolen from the treasury of the dwarves. It's magical nature prevents any heavy attacks, but its jabs can be devastating.")
Buckler = Weapon("Buckler", 20, 70, "Glorified orc shield that the elves ditched. It deals a good amount of damage, and its magical core allows you to deal a devastating hit upon heavy strikes.")
MorningStar = Weapon("Morning Star", 40, 40, "")
Katana = Weapon("Katana", 37, 39)
WarAxe = Weapon("War Axe", 41, 38)
MeteorHammer = Weapon("Meteor Hammer", 27, 48)

Weaponlist = [Longsword, Halberd, Smallsword, Rapier, DarkSpear, Buckler, MorningStar, Katana, WarAxe, MeteorHammer]

## PLAYERS WEAPON SELECTION

for i, weapon in enumerate(Weaponlist):
    print(f"{i+1}: {weapon.wname}")

user_input = input("Enter weapon number to select, or 'i' followed by number for info: ").strip().lower()

if user_input.startswith('i'): # Try to get the index after 'i'
    index_str = user_input[1:]
    if index_str.isdigit():
        index = int(index_str) - 1  # Subtract 1 for zero-based index
        if 0 <= index < len(Weaponlist):
            weapon = Weaponlist[index]
            print(f"Info about {weapon.wname}:") 
            # Here you’d print the additional info you have about the weapon
            # For now, you could print weapon damage as example:
            print(f"Damage: {weapon.wdamage}, Special Damage: {weapon.wspecial_damage}")
        else:
            print("Invalid weapon number for info.")
    else:
        print("Please provide a number after 'i' for info.")
else:
    # Assume they entered just a number to select
    if user_input.isdigit():
        index = int(user_input) - 1
        if 0 <= index < len(Weaponlist):
            weapon = Weaponlist[index]
            print(f"You have selected: {weapon.wname}")
            # Continue with selection logic here
        else:
            print("Invalid weapon number selected.")
    else:
        print("Invalid input format. Please enter a number or 'i' followed by a number.")

## BASE STATS SECTION  

base_health = 150
endurance_stat = 30
agility_stat = 20
shield_stat = 20
added_health = calculate_player_health(base_health, endurance_stat, agility_stat)
endured_shield = calculate_player_shield(shield_stat, endurance_stat)

you = Fighter("You", added_health, selected_weapon, endured_shield)
enemy = Enemy(random.choice(enemy_names), selected_health(difficulty_multiplier), random_attack(difficulty_multiplier), random_shield(difficulty_multiplier))

## PLAYERS STATISTICS SELECTION

## PRE-COMBAT SECTION

## COMBAT SECTION



## POST-COMBAT REWARDS SECTION