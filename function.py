# Write a function describe_animal that takes the animal dictionary
# as created by create_animal function and returns a message (string)
# describing the animal including its sound.
def describe_animal(animal):
  if animal == "dog":
    return animal, "woof"
  elif animal == "cat":
    return animal, "meow"
  elif animal == "lion":
    return animal, "roar"
# Write function feed_animal that takes animal name and returns a
# message showing that the animal was fed.
def feed_animal():
  return "Animal was fed."
# Write a function print_animal_sounds that takes list of animals
# which is list of animal dictionaries. The function should iterate
# over the dictionary and print animal names and sounds.
def print_animal_sounds(animals):
  for animal_detail in animals:
    print(animal_detail)