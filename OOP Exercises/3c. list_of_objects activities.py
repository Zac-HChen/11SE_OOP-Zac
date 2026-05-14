# Learning intentions:
# - Create a list of pets
# - Use a for loop to print out various information about pets

class Pet:
    def __init__(self, name, category, age = 0):
        self.name = name
        self.category = category
        self.age = age
        self.ccard = 'unknown'
        self.vaccinated = True

    def __str__(self):
        payment_status = 'unregistered'
        if len(self.ccard) == 19:
            payment_status = 'registered'
        
        my_status = 'Name: ' + self.name + '\nCategory: ' + self.category + '\nAge: ' + str(self.age) + '\nPayment_status: ' + payment_status + '\nVaccinated: ' + str(self.vaccinated)
        return my_status
    
p1 = Pet('Bonnie', 'Cat', 4)
p2 = Pet('Clyde', 'Dog', 7)
p3 = Pet(category = 'Rabbit', name = 'Ruby', age = 13)
p4 = Pet(age = 4, name = 'Jean', category = 'Ender Dragon')
p5 = Pet(name = 'William', category = 'Warden')

pets = [p1, p2, p3, p4, p5]

for pet in pets:
    print(pet)
    print('')


#ACTIVITIES:
#1. Add another pet to the list (try different methods)
#2. Vaccinate each pet in the list