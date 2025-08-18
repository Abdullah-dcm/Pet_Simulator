#import os
def save_data(name , species):
  with open("pet.txt", "w") as file:
    file.write(f"{name},{species}\n")

save_data("tom", "dog")

def load_data(name , species):
  with open("Pets.txt", "r") as file:
    data = file.read()
    name = data.split(",")
    print(f"name of pet is {name} and its species is {species}")
 # os.remove('pet.txt')


print("offside")