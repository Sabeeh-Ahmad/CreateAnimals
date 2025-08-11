import animal_utils

num_kids = int(input("How many kids want to create animal?: "))

for i in range(num_kids):
  name = input("Enter your name: ").capitalize()
  animal_name = input("Enter animal's name: ")
  animal_species = input("Enter animal's species: ")

  animal_utils.create_animal(animal_name, animal_species)
  animal_sound = f"{name}'s {animal_name} the {animal_species} says {animal_utils.get_animal_sound(animal_species)}"
  print(animal_sound)