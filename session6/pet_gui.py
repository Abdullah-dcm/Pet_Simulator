import tkinter as tk
from pet_model import Pet

# Create a pet instance to use the imported class
my_pet = Pet("Buddy", "Dog")

window = tk.Tk()
window.title("Pet Game")
window.geometry("500x300")

# Add a label to display pet information
label = tk.Label(window, text="Welcome to the Pet Game!", font=("Arial", 16))
label.pack(pady=5)

name_label = tk.Label(window, text="Pet Name")
name_label.pack()
name_pet = tk.Entry(window)
name_pet.pack()

species_label = tk.Label(window, text="Pet Species")
species_label.pack()
species_pet = tk.Entry(window)
species_pet.pack()

def create_pet(name, species):
    global my_pet
    my_pet = Pet(name, species)
    label.config(text=f"Pet created: {my_pet.name} the {my_pet.species}")

button = tk.Button(window, text="Create Pet", command=lambda: create_pet(name_pet.get(), species_pet.get()))
button.pack(pady=10)

status_button = tk.Button(window, text="Show Status", command=lambda: label.config(text=my_pet.get_status()))
status_button.pack(pady=10)


def create_pet():
    global pet 
    name = name_pet.get()
    species = species_pet.get()
    pet = Pet(name, species)
    status1_label.config(text=f"Pet created: {pet.name} the {pet.species}")


status1_label = tk.Label(window, text="No pet was created")
status1_label.pack(pady=10)

feed_button = tk.Button(window, text="Feed", command=lambda: my_pet.feed())
feed_button.pack(pady=10)
play_button = tk.Button(window, text="Play", command=lambda: my_pet.play())
play_button.pack(pady=10)
rest_button = tk.Button(window, text="Rest", command=lambda: my_pet.rest())
rest_button.pack(pady=10)



window.mainloop()