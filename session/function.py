def greet():
  print("Welcome to the Animal World!")

def greet_animal(name):
  print(f"Welcome, {name} the animal!")

def feed_animal(name):
  return f"You fed {name}!"

def describe_animal(animal):
  from animal_utils import get_animal_sound
  sound = get_animal_sound(animal['species'])
  return f"{animal['name']} is a {animal['species']} and it says {sound}!"

def print_animal_sounds(animal_list):
  from animal_utils import get_animal_sound
  for animal in animal_list:
      print(f"{animal['name']} says {get_animal_sound(animal['species'])}")