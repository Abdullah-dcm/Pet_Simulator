def get_animal_sound(species):
  
  if species == "dog":
      return "Woof!"
  elif species == "cat":
      return "Meow!"
  elif species == "lion":
      return "Roar!"
  else:
      return "???"

def create_animal(name, species):
 
  return {
      "name": name,
      "species": species
  }   