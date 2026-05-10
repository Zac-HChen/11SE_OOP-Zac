# Learning intentions:
# - Create a class pet with same information as in previous examples
# - Create an object instance of class pet

class Pet:
    def _init_(self, name, category, age):
        self.name = name
        self.category = category
        self.age = age
        self.vaccinated = False
        self.ccard = "unknown"
        self.billing_address = "unknown"
        self.owner_name = "unknown"
        self.account_balance = 0

name = "Bonnie"
animal_category = "Cat"
age = 3
vaccinated = True
ccard = "3254 6879 5732 2169"
billing_address = "17 Park Drive, The Shire 3695"
owner_name = "Annie Jenkins"
account_balance = 129.25

#ACTIVITIES:
#1. Print out vaccination status of Bonnie
#2. Create another pet named Foxy who is a dog
#3. Add the following attributes to the pet class:
# - credit card
# - billing address
# - owner name (preset to unknown)
# - account balance (pre set to 0)

p1 = Pet('Bonnie', 'Cat', 3)
p2 = Pet('Foxy', 'Dog', 5)

print(p1.name)
print(p1.category)
print(p1.vaccinated)

p1.owner_name = "Annie"
p1.ccard = "3254 6879 5732 2169"
p1.billing_address = "17 Park Drive, The Shire 3695"
p1.account_balance = 129.25

print(p1.owner_name)
print(p1.ccard)
print(p1.billing_address)

print(p2.name)
print(p2.category)
print(p2.vaccinated)

p2.owner_name = "John"
p2.ccard = "4288 9732 5484 1810"
p2.billing_address = "21 Park Drive, The Shire 3695"
p2.account_balance = 145.95

print(p2.owner_name)
print(p2.ccard)
print(p2.billing_address)
print(p2.account_balance)