from ..function import greet, greet_animal
from animal_utils import create_animal, get_animal_sound

greet()
greet_animal("Max")

animal = create_animal("Leo", "cat")
print(animal)

sound = get_animal_sound(animal["species"])
print(f"{animal['name']} says {sound}")



