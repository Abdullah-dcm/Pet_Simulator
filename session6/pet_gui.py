import tkinter as tk
from pet_model import Pet
import os
import sys

# Set display for remote/VPN connections
if 'DISPLAY' not in os.environ:
    os.environ['DISPLAY'] = ':0'

try:
    # Create a pet instance to use the imported class
    my_pet = Pet("Buddy", "Dog")

    window = tk.Tk()
    window.title("Pet Game")
    window.geometry("500x300")
except tk.TclError as e:
    print("Error: Cannot create GUI display. This might be due to VPN/remote connection issues.")
    print("Try using the command line version instead or check your display settings.")
    sys.exit(1)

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
    if name and species:
        my_pet = Pet(name, species)
        label.config(text=f"Pet created: {my_pet.name} the {my_pet.species}")
        status1_label.config(text=my_pet.get_status())
    else:
        label.config(text="Please enter both name and species!")

def update_status():
    status1_label.config(text=my_pet.get_status())

def feed_pet():
    my_pet.feed()
    update_status()

def play_pet():
    my_pet.play()
    update_status()

def rest_pet():
    my_pet.rest()
    update_status()

button = tk.Button(window, text="Create Pet", command=lambda: create_pet(name_pet.get(), species_pet.get()))
button.pack(pady=10)

status_button = tk.Button(window, text="Show Status", command=lambda: label.config(text=my_pet.get_status()))
status_button.pack(pady=10)

status1_label = tk.Label(window, text="No pet was created")
status1_label.pack(pady=10)

feed_button = tk.Button(window, text="Feed", command=feed_pet)
feed_button.pack(pady=10)
play_button = tk.Button(window, text="Play", command=play_pet)
play_button.pack(pady=10)
rest_button = tk.Button(window, text="Rest", command=rest_pet)
rest_button.pack(pady=10)



try:
    window.mainloop()
except KeyboardInterrupt:
    print("\nGame closed by user")
except Exception as e:
    print(f"An error occurred: {e}")
    print("The GUI may not be compatible with your current connection setup.")