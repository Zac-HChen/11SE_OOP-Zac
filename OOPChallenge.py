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
    def __init__(self,name, base_health, weapon, shield):
        self.name = name
        self._health = base_health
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
    return base_health + random.randint(endurance/2, endurance*2) + random.randint(agility/2, agility*2)

def calculate_player_shield(shield, endurance):
    return shield + random.randint(endurance/2, endurance*2)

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

## STATUS EFFECTS

class Status:
    def __init__(self,)

## WEAPONS LIST

class Weapon:
    def __init__(self,wdamage, wspecial_damage):
        self.wdamage = wdamage
        self.wspecial_damage = wspecial_damage

Longsword = Weapon(30, 45)
Halberd = Weapon(40, 35)
Smallsword = Weapon(20, 50)
Rapier = Weapon(28, 50)
DarkSpear = Weapon(70, 0)
Buckler = Weapon(20, 70)
MorningStar = Weapon(40, 40)
Katana = Weapon(37, 39)
WarAxe = Weapon(41, 38)
MeteorHammer = Weapon(27, 48)

Weaponlist = [Longsword, Halberd, Smallsword, Rapier, DarkSpear, Buckler, MorningStar, Katana, WarAxe, MeteorHammer]

## PLAYERS WEAPON SELECTION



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