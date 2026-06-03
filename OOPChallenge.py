###*/*CHECKLIST*\*
## IMPORTANT
#Form a stats system for the player with a round function and int function that caps at 100 total points
#Create a simple weapon list for the player's characters
#Create a number of status effects that can be applied to enemies
#Form a turn based combat that allows the player to pick their attack type
#Create a difficulty multiplier that scales with every encounter
#Create a critical attack system
#Allow post-combat rewards after every encounter

## NOT AS IMPORTANT
# Create lore for the action


import random # Imports the random module for use in damage calculations, enemy generation, and effect chances

## PLAYER INFORMATION SECTION
difficulty_multiplier = 1 # Changes the enemy's health, damage, and shield depending on chance after every victorious battle

class Fighter: # Creates the base class that the player will be running off
    def __init__(self, name, base_health, weapon, shield): # Defines the core attributes every Fighter has
        self.name = name # The fighter's display name
        self._health = base_health # Important component for later, used in 'added_health, which uses stats to form the player's health'
        self.weapon = weapon # The weapon object the fighter is using
        self.shield = shield # The fighter's base shield value
        self.active_effects = [] # Tracks ongoing status effects (bleed, poison) currently applied to this fighter

    ## PLAYER STATISTICS DEFINITIONS
    def stats(self, strength, agility, intelligence, endurance): # Assigns the four core stats to the fighter, called after point allocation
        self.strength_points = strength # Increases attack damage
        self.agility_points = agility # Currently stored for future use
        self.intelligence_points = intelligence # Currently stored for future use
        self.endurance_points = endurance # Increases effective shield by reducing incoming damage

    def report(self): # Prints the fighter's current name and health
        print(self.name + ":" + " Health: " + str(self._health))

    def is_dead(self): #Death function, checks if the player is dead
        if self._health <= 0:
            return True
        else:
            return False

## COMBAT FUNCTION

    def normal_attack(self): # Calculates a normal attack damage value using weapon damage and strength
        min_damage = int(self.weapon.wdamage / 2) + (self.strength_points * 2) # Minimum roll: half weapon damage plus strength bonus
        max_damage = int(self.weapon.wdamage * 2) + (self.strength_points * 2) # Maximum roll: double weapon damage plus strength bonus
        attack_power = min(random.randint(min_damage, max_damage), 60) #Forms a random range for the damage dealt and adds strength damage, capped at 60
        return attack_power

    def special_attack(self): # Calculates a special attack using wspecial_damage instead of wdamage, with a higher strength multiplier
        smin_damage = int(self.weapon.wspecial_damage * 1) + (self.strength_points * 3) # Minimum roll: full special damage plus higher strength bonus
        smax_damage = int(self.weapon.wspecial_damage * 3) + (self.strength_points * 3) # Maximum roll: triple special damage plus higher strength bonus
        special_power = min(random.randint(smin_damage, smax_damage), 80) # Capped at 80 to prevent one-shots
        return special_power

    def defend(self, attack_power): #Defines a simple shielding mechanic
        damage = attack_power - (self.shield + (self.endurance_points * 3)) #Formula is the damage dealt negated by shield points
        if damage > 0: #If the damage was more than zero, the damage is dealt to the character
            self._health -= damage
        return damage if damage > 0 else 0 # Returns the actual damage taken, or 0 if the shield absorbed it all

    def heal(self): # Restores a random amount of health based on the weapon's normal damage stat
        healing_potency = random.randint(int(self.weapon.wdamage / 4), int(self.weapon.wdamage * 3)) # Range is quarter to triple of weapon damage
        self._health += healing_potency
        return healing_potency


def calculate_player_health(base_health, endurance, agility): # Adds random bonuses from endurance and agility on top of base health
    return base_health + random.randint(int(endurance / 2), int(endurance * 2)) + random.randint(int(agility / 2), int(agility * 2))

def calculate_player_shield(shield, endurance): # Adds a random endurance bonus on top of the base shield value
    return shield + random.randint(int(endurance / 2), int(endurance * 2))

## ENEMY INFORMATION SECTION
class Enemy(Fighter): #defines the enemy as similar in terms of stats against the player
    def __init__(self, name, base_health, weapon, shield):
        super().__init__(name, base_health, weapon, shield) #"super()" prevents the enemy's definition from overriding the player's
        self.strength_points = 0 # Enemies don't use stat-based attack scaling
        self.agility_points = 0
        self.intelligence_points = 0
        self.endurance_points = 0 # Enemies don't use endurance-based damage reduction; their shield value is used directly in Fighter.defend()

    def normal_attack(self): #Same attack function, but adds the magic value to attack power
        attack_power = random.randint(int(self.weapon / 2), int(self.weapon * 2)) # Enemy weapon is a raw integer, not a Weapon object
        return attack_power

    def is_dead(self):
        if self._health <= 0:
            return True
        else:
            return False

def selected_health(difficulty_multiplier): # Generates enemy HP, scaling upward with difficulty
    return random.randint(200, int(150 * 2)) + (difficulty_multiplier * 10)

def random_attack(difficulty_multiplier): # Generates enemy attack power, scaling upward with difficulty
    return random.randint(40, int(50 * 2)) + (difficulty_multiplier * 5)

def random_shield(difficulty_multiplier): # Generates enemy shield value, scaling upward with difficulty
    return random.randint(30, 40) + (difficulty_multiplier * 5)

enemy_names = ["Orc Warrior", "Orc Fighter", "Dwarf Knight", "Dwarf Mercenary", "Assassin", "Skeleton Combatant", "Troll Lurker"] # Pool of names randomly assigned to each enemy encounter

## WEAPONS LIST

class Weapon: # Defines a weapon with normal and special damage stats, flavour text, and optional status effects
    def __init__(self, wname, wdamage, wspecial_damage, wlore, special_effects=None):
        self.wname = wname
        self.wdamage = wdamage # Used in normal_attack() and heal()
        self.wspecial_damage = wspecial_damage # Used in special_attack()
        self.wlore = wlore # Flavour text shown in the weapon info screen
        self.special_effects = special_effects if special_effects else [] # Effects only trigger on special attack

class BleedingEffect: # A timed damage-over-time effect that lasts 3 rounds then expires
    def __init__(self):
        self.duration = 3  # lasts for 3 rounds
        self.damage_per_round = 10

class PoisonEffect: # A permanent damage-over-time effect that lasts the entire encounter
    def __init__(self, damage_per_round):
        self.damage_per_round = damage_per_round
        self.active = True  # The effect starts as active

def crit_chance(intelligence_points): # Calculates crit chance from intelligence; base 10%, +0.5% per point, capped at 50%
    chance = 0.10 + (intelligence_points * 0.005)
    return min(chance, 0.50) # Cap at 50% so crits never become guaranteed

def apply_special_effects(weapon, target): # Reads a weapon's special_effects list and appends fresh instances to the target's active_effects
    for effect in weapon.special_effects:
        if isinstance(effect, BleedingEffect): # Creates a new BleedingEffect so duration is independent per application
            target.active_effects.append(BleedingEffect())
            print(f"{target.name} is BLEEDING! They will take {effect.damage_per_round} damage for {effect.duration} rounds.")
        elif isinstance(effect, PoisonEffect): # Creates a new PoisonEffect with the same damage value as the weapon's definition
            target.active_effects.append(PoisonEffect(effect.damage_per_round))
            print(f"{target.name} is POISONED! They will take {effect.damage_per_round} damage per round.")

def process_effects(target): # Iterates through all active effects on a target, deals their damage, and removes expired ones
    effects_to_remove = [] # Collects expired effects separately to avoid modifying the list mid-iteration
    for effect in target.active_effects:
        if isinstance(effect, BleedingEffect):
            target._health -= effect.damage_per_round
            effect.duration -= 1 # Counts down each round; effect is removed when it reaches 0
            print(f"{target.name} bleeds for {effect.damage_per_round} damage! ({effect.duration} rounds remaining)")
            if effect.duration <= 0:
                effects_to_remove.append(effect)
                print(f"The bleeding on {target.name} has stopped.")
        elif isinstance(effect, PoisonEffect):
            if effect.active: # Poison deals damage every round for the full encounter with no expiry
                target._health -= effect.damage_per_round
                print(f"{target.name} takes {effect.damage_per_round} poison damage!")
    for effect in effects_to_remove: # Removes expired bleeding effects after the loop finishes
        target.active_effects.remove(effect)

Longsword = Weapon("Longsword", 30, 45, "Crafted by a human expert blacksmith, this blade was made for prolonged use, it's consistent and reliable. It is your best friend.")
Halberd = Weapon("Halberd", 40, 35, "This weapon is antique to non-combatants, its blade and spikes are incredible, but showy attacks seem to weaken it.")
Smallsword = Weapon("Smallsword", 20, 50, "The evolution of the rapier, considered worse in combat than its predecessor, though. Special attack inflicts BLEEDING.", special_effects=[BleedingEffect()])
Rapier = Weapon("Rapier", 28, 50, "The predecessor to the smallsword, with one of the better handguards as well as a good aesthetic style.")
DarkSpear = Weapon("Dark Spear", 70, 0, "Stolen from the treasury of the dwarves. It's magical nature prevents any heavy attacks, but its jabs can be devastating.")
Buckler = Weapon("Buckler", 20, 70, "Glorified elven shield that the elves ditched. It deals a good amount of damage, and its magical core allows you to deal a devastating hit upon heavy strikes.")
MorningStar = Weapon("Morning Star", 40, 40, "A mace made to kill, but... it surprisingly isn't as powerful as thought. Special attack inflicts BLEEDING and POISON.", special_effects=[BleedingEffect(), PoisonEffect(5)])
Katana = Weapon("Katana", 37, 39, "Standard Japanese blade, crafted for warriors, it's proficient at fast cutting, but heavy strikes with it doesn't make much difference.")
WarAxe = Weapon("War Axe", 41, 38, "Axe found by a relic seeker, created during the era of the Orc-Elven war, it's heavy attack is weaker than a normal attack.")
MeteorHammer = Weapon("Meteor Hammer", 27, 48, "It's really just a rope and scrap metal ball, but it packs one hell of a punch.")

Weaponlist = [Longsword, Halberd, Smallsword, Rapier, DarkSpear, Buckler, MorningStar, Katana, WarAxe, MeteorHammer] # Master list used to display weapon selection and look up by index

## LOREDUMP TIME!!!!! YIPEEEEEE YIPEEEEEE YIPEEE I'M LOSING MY MIDNDDDDDDDNDDNDNDNDNDND IT'S 9:30PM AND I'M STILL NOT DONE WITH THIS!!!!!

print("It's a weird world, really. Growing up, You wanted to be a warrior, an adventurer. For years, it was fruitless, no guild wanted You, no party wanted to accept a kid whose movtivation ran on hopes and dreams... But you didn't need anybody else.")
print(" ")
print("In front of You laid a chest. An elder had told them 'That chest, it's enchanted. If you try to take more than one weapon, it'll bite your hand straight off, don't be stupid, kid.'")
print(" ")
print("With the warning floating in the back of their mind, they could finally choose one of 10 weapons. Any of these weapons could fulfill their dreams, and they can choose now.")

## PLAYERS WEAPON SELECTION

weapon_selected = False

while True: # Show the selection menu
    print("Weapons List:")
    for idx, weapon in enumerate(Weaponlist):
        print(f"{idx + 1}: {weapon.wname}")
    print("Type a number to select a weapon, 'i' plus number (e.g., i2) to see info.")

    user_input = input("Your choice: ").strip().lower()

    if user_input.startswith('i'): # 'i' prefix triggers the info view for a weapon
        index_str = user_input[1:]
        if index_str.isdigit():
            index = int(index_str) - 1
            if 0 <= index < len(Weaponlist):
                weapon = Weaponlist[index]
                print(f"Info about {weapon.wname}: {weapon.wlore}")
                print(f"Damage: {weapon.wdamage}, Special Damage: {weapon.wspecial_damage}") # Now, pause for user to press 'b'
                while True:
                    back_input = input("Press 'b' to return: ").strip().lower()
                    if back_input == 'b':
                        break  # Returns to main menu
            else:
                print("Invalid weapon number for info.")
        else:
            print("Please provide a valid number after 'i' for info.")
    elif user_input.isdigit(): # A plain number selects a weapon
        index = int(user_input) - 1
        if 0 <= index < len(Weaponlist):
            weapon = Weaponlist[index]
            print(f"You have selected: {weapon.wname}") # Pause for user to press 'b' before returning
            weapon_selected = True
            while True:
                confirm = input(f"Are you sure you want to select {weapon.wname}? (y/n): ").strip().lower()
                if confirm == 'n':
                    weapon_selected = False
                    print('Reselect your desired weapon.')
                    break  # Returns to main menu
                else:
                    weapon = Weaponlist[index]
                    selected_weapon = weapon
                    print(f"You have selected: {weapon.wname}")
                    break
        else:
            print("Invalid weapon number selected.")
    else:
        print("Invalid input. Please enter a number or 'i' plus a number.")
    if weapon_selected:
        break

## BASE STATS SECTION

base_health = 150
endurance_stat = 30
agility_stat = 20
shield_stat = 20
added_health = calculate_player_health(base_health, endurance_stat, agility_stat) # Player's final HP is base + random endurance and agility bonuses
endured_shield = calculate_player_shield(shield_stat, endurance_stat) # Player's final shield is base + random endurance bonus
selected_weapon = Weaponlist[index]

you = Fighter("You", added_health, selected_weapon, endured_shield) # Creates the player Fighter using the calculated health, chosen weapon, and shield
enemy = Enemy(random.choice(enemy_names), selected_health(difficulty_multiplier), random_attack(difficulty_multiplier), random_shield(difficulty_multiplier)) # Creates the first enemy with randomised stats


## PLAYERS STATISTICS SELECTION

allocated_points = 50 # Total points available to distribute across the four stats
total_allocated = 0

while total_allocated != allocated_points: # Repeats until the player has spent exactly 50 points
    try:
        strength = int(input("Enter points for Strength: "))
        agility = int(input("Enter points for Agility: "))
        intelligence = int(input("Enter points for Intelligence: "))
        endurance = int(input("Enter points for Endurance: "))
    except ValueError: # Catches non-integer input and restarts the loop
        print("Invalid input. Please enter whole numbers only.")
        continue

    total_allocated = strength + agility + intelligence + endurance

    if total_allocated > allocated_points:
        print("You applied too many points! You went over by ", abs(int(total_allocated - allocated_points)), " points!")
    elif total_allocated < allocated_points:
        print("That's too few points. You have ", abs(int(total_allocated - allocated_points)), " points left. Try again.")
    else:
        print("Perfect! You've allocated all your points.")
        break

you.stats(strength, agility, intelligence, endurance) # Applies the allocated stats to the player Fighter object

## COMBAT LOOP

while True: # Outer loop runs one full encounter per iteration; breaks when the player dies or chooses to stop

    ## COMBAT SECTION

    special_cooldown = 0   # Rounds remaining before special attack can be used again
    heal_cooldown = 0      # Rounds remaining before heal can be used again
    you.active_effects = [] # Clears any leftover status effects from the previous encounter
    enemy = Enemy(random.choice(enemy_names), selected_health(difficulty_multiplier), random_attack(difficulty_multiplier), random_shield(difficulty_multiplier)) # Spawns a fresh enemy using the current difficulty multiplier

    print(f"\nA {enemy.name} appears!")

    while not you.is_dead() and not enemy.is_dead(): # Inner loop runs one round per iteration until either fighter dies
        print(f"Your HP: {you._health} | {enemy.name} HP: {enemy._health}")
        if special_cooldown > 0:
            print(f"Special attack on cooldown ({special_cooldown} rounds remaining)")
        if heal_cooldown > 0:
            print(f"Heal on cooldown ({heal_cooldown} rounds remaining)")
        print("Actions: (a) Normal Attack | (s) Special Attack | (h) Heal")
        action = input("Your choice: ").strip().lower()

        print("----------------")

        if action == 'a': # Normal attack: rolls damage, checks for crit, applies to enemy through defend()
            damage = you.normal_attack()
            player_crit = random.randint(1, 5) == 1 # 20% chance to crit
            if player_crit:
                damage = int(damage * 1.5) # Crit multiplies damage by 1.5x before shield reduction
            dealt = enemy.defend(damage)
            print(f"You used Normal Attack!")
            if player_crit:
                print(f"Critical hit!")
            print(f"You dealt {dealt} damage to {enemy.name}!")

        elif action == 's': # Special attack: uses wspecial_damage, triggers weapon effects, starts 4-round cooldown
            if special_cooldown > 0:
                print(f"Special attack is on cooldown for {special_cooldown} more round(s)!")
                continue
            damage = you.special_attack()
            player_crit = random.randint(1, 5) == 1 # 20% chance to crit
            if player_crit:
                damage = int(damage * 1.5) # Crit multiplies damage by 1.5x before shield reduction
            dealt = enemy.defend(damage)
            print(f"You used Special Attack!")
            if player_crit:
                print(f"Critical hit!")
            print(f"You dealt {dealt} damage to {enemy.name}!")
            apply_special_effects(you.weapon, enemy) # Applies bleed/poison if the weapon has special_effects
            special_cooldown = 4

        elif action == 'h': # Heal: restores a random amount of HP based on weapon damage, starts 2-round cooldown
            if heal_cooldown > 0:
                print(f"Heal is on cooldown for {heal_cooldown} more round(s)!")
                continue
            restored = you.heal()
            print(f"You used Heal!")
            print(f"You restored {restored} HP!")
            heal_cooldown = 2

        else:
            print("Invalid action.")
            continue

        process_effects(enemy) # Ticks bleed and poison on the enemy after the player's action

        if enemy.is_dead():
            print("----------------")
            print(f"You defeated the {enemy.name}!")
            break

        print("----------------")
        enemy_damage = enemy.normal_attack()
        enemy_crit = random.randint(1, 5) == 1 # 20% chance for the enemy to crit
        if enemy_crit:
            enemy_damage = int(enemy_damage * 1.5) # Enemy crit also multiplies by 1.5x before shield reduction
        dealt_to_you = you.defend(enemy_damage)
        print(f"{enemy.name} attacks!")
        if enemy_crit:
            print(f"Critical hit!")
        if dealt_to_you > 0:
            print(f"{enemy.name} deals {dealt_to_you} damage to You!")
        else:
            print(f"{enemy.name}'s attack dealt no damage!")

        if random.randint(1, 5) == 1: # 20% chance for the enemy's attack to inflict bleeding on the player
            bleed = BleedingEffect()
            you.active_effects.append(bleed)
            print(f"The {enemy.name}'s attack causes you to BLEED! You will take {bleed.damage_per_round} damage for {bleed.duration} rounds.")

        process_effects(you) # Ticks bleed and poison on the player after the enemy's action

        if special_cooldown > 0:
            special_cooldown -= 1 # Counts down each round after the enemy's turn
        if heal_cooldown > 0:
            heal_cooldown -= 1 # Counts down each round after the enemy's turn

        if you.is_dead():
            print("----------------")
            print("You have been defeated!")
            break

        print("----------------")

    if you.is_dead(): # If the player died, exit the outer combat loop entirely
        break

    ## POST-COMBAT REWARDS SECTION

    reward_points = random.randint(5, 15) # Grants between 5 and 15 bonus stat points after each victory
    print(f"\nVictory! You earned {reward_points} stat points.")

    if random.random() < 0.4: # 40% chance to increase difficulty after each won encounter
        difficulty_multiplier += 1
        print(f"The difficulty has increased! Difficulty is now {difficulty_multiplier}.")

    total_allocated = 0
    print(f"Distribute your {reward_points} points:")

    while total_allocated != reward_points: # Repeats until the player spends exactly the reward amount
        try:
            add_strength = int(input("Add points to Strength: "))
            add_agility = int(input("Add points to Agility: "))
            add_intelligence = int(input("Add points to Intelligence: "))
            add_endurance = int(input("Add points to Endurance: "))
        except ValueError: # Catches non-integer input and restarts the allocation loop
            print("Invalid input. Please enter whole numbers only.")
            continue

        total_allocated = add_strength + add_agility + add_intelligence + add_endurance

        if total_allocated > reward_points:
            print("You applied too many points! You went over by ", abs(int(total_allocated - reward_points)), " points!")
        elif total_allocated < reward_points:
            print("That's too few points. You have ", abs(int(total_allocated - reward_points)), " points left. Try again.")
        else:
            strength += add_strength # Adds the new points on top of the running stat totals
            agility += add_agility
            intelligence += add_intelligence
            endurance += add_endurance
            you.stats(strength, agility, intelligence, endurance) # Re-applies all stats to the Fighter object with updated values
            print(f"Stats updated! Strength: {strength} | Agility: {agility} | Intelligence: {intelligence} | Endurance: {endurance}")
            break

    again = input("\nContinue to the next encounter? (y/n): ").strip().lower()
    if again != 'y': # Any input other than 'y' ends the session
        print("You rest your blade. Until next time.")
        break