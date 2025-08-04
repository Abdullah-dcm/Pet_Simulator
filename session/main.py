from function import greet, greet_animal
from animal_utils import create_animal, get_animal_sound

def main():
    # Use the greet function
    greet()
    
    # Create some animals
    dog = create_animal("Buddy", "dog")
    cat = create_animal("Whiskers", "cat")
    lion = create_animal("Simba", "lion")
    
    # Greet the animals
    greet_animal(dog["name"])
    greet_animal(cat["name"])
    greet_animal(lion["name"])
    
    # Show animal sounds
    print(f"{dog['name']} says: {get_animal_sound(dog['species'])}")
    print(f"{cat['name']} says: {get_animal_sound(cat['species'])}")
    print(f"{lion['name']} says: {get_animal_sound(lion['species'])}")

if __name__ == "__main__":
    main()

