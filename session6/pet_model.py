class Pet:
  def __init__(self, name, species):
      self.name = name
      self.species = species
      self.hunger = 5
      self.energy = 5
      self.happiness = 5


  def feed(self):
      if self.hunger > 0:
          self.hunger -= 1

  def play(self):
      if self.energy > 0:
          self.happiness += 1
          self.energy -= 1
          self.hunger += 1

  def rest(self):
      if self.energy < 10:
          self.energy += 2

  def get_status(self):
      return f"Species: {self.species} | Hunger: {self.hunger} | Energy: {self.energy} | Happiness: {self.happiness}"

  def to_csv(self):
      return f"{self.name},{self.species},{self.hunger},{self.energy},{self.happiness}"

  @classmethod
  def from_csv(cls, line):
      parts = line.strip().split(',')
      pet = cls(parts[0], parts[1])
      pet.hunger = int(parts[2])
      pet.energy = int(parts[3])
      pet.happiness = int(parts[4])
      return pet