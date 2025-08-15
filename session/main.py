from function import describe_animal, feed_animal, print_animal_sounds
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from animal_utils import create_animal

animal1 = create_animal("oreo", "cat")
animal2 = create_animal("puppy", "dog")

print(describe_animal(animal1))
print(describe_animal(animal2))

print(feed_animal(animal1["name"]))

animals = [animal1, animal2]
print_animal_sounds(animals)










print("._.")
print(":)")
print(":(")
print("T-T")
print(".-.")
print(")-(")
print(":3")
print("")
print("")
print("")
print("")
print("")
print("")
print("")
print("")





