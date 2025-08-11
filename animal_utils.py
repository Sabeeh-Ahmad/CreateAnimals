# Utility functions

# Define get_animal_sound() function that returns the sound associated
# to the given species name as parameter.
def get_animal_sound(species):
  if species == "dog":
    return "woof"
  elif species == "cat":
    return "meow"
  elif species == "lion":
    return "roar"
  else:
    return "Animal sound not found"
# Define create_animal() function that takes name and species of animal
# and returns a dictionary containing 'name' and 'species' keys.
def create_animal(name, species):
  animal = {"name": name, "species": species}
  print(animal)