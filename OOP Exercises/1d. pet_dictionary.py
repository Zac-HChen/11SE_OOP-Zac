#Tutorial 4 Dictionaries
#1 Create a Dictionary that stores pet information
#2 Change values within the dictionary
#3 Add values to the dictionary

pet1 = {
'name' : 'Bonnie',
'animal category' : 'Cat',
'age' : 3,
'vaccinated' : True,
'credit card' : '3423 2326 7543 1234',
'billing address' : '17 Park Drive, The Shire 3695',
'owner name' : 'Annie Jenkins',
'account balance' : 129.95,
}

pet1['vaccinated'] = "Orion Hunter"

for item in pet1:
    print(item, ':', pet1[item])



#ACTIVITIES:
#1. Change name to Miss Bonnie
#2. Increase age by 1
#3. Create another pet who is a dog, fill in all the fields

pet1['name'] = "Miss Bonnie"
pet1['age'] += 1

pet2 = {
'name' : 'Nerd',
'animal category' : 'Dog',
'age' : 2,
'vaccinated' : True,
'credit card' : '3423 2326 7543 1234',
'billing address' : '17 Park Drive, The Shire 3695',
'owner name' : 'Annie Jenkins',
'account balance' : 129.95,
}

print('')
for item in pet1:
    print(item, ":", pet1[item])

print('')
for item in pet2:
    print(item, ":", pet2[item])