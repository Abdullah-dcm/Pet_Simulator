
import tkinter as tk
from pet_model import Pet
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import save_pets, load_pets

window = tk.Tk()
window.title("Pet Game")
window.geometry("500x300")

# Set display for remote/VPN connections
if 'DISPLAY' not in os.environ:
    os.environ['DISPLAY'] = ':0'

my_pet = None
selected_pet = None
pets = []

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

pet_listbox = tk.Listbox(window)
pet_listbox.pack(pady=10)

def select_pet(event):
    global selected_pet
    selection = pet_listbox.curselection()
    if selection:
        index = selection[0]
        selected_pet = pets[index]
        status1_label.config(text=selected_pet.get_status())

pet_listbox.bind('<<ListboxSelect>>', select_pet)

def create_pet():
    global my_pet
    name = name_pet.get()
    species = species_pet.get()
    if name and species:
        new_pet = Pet(name, species)
        pets.append(new_pet)
        pet_listbox.insert(tk.END, new_pet.name)
        my_pet = new_pet
        selected_pet = new_pet
        name_pet.delete(0, tk.END)
        species_pet.delete(0, tk.END)
        label.config(text=f"Pet created: {new_pet.name} the {new_pet.species}")
        status1_label.config(text=new_pet.get_status())

def update_status():
    if selected_pet:
        status1_label.config(text=selected_pet.get_status())

def feed_pet():
    if selected_pet:
        selected_pet.feed()
        update_status()

def play_pet():
    if selected_pet:
        selected_pet.play()
        update_status()

def rest_pet():
    if selected_pet:
        selected_pet.rest()
        update_status()
                             
def save_to_file():
    save_pets("pets.txt", pets)
    status1_label.config(text="Pets saved to file")

def load_from_file():
    global selected_pet, pets
    pets.clear()
    pet_listbox.delete(0, tk.END)
    pet = None
    loaded = load_pets("pets.txt")
    pets.extend(loaded)
    status1_label.config(text="Pets are loaded in listbox")
    for pet in pets:
        pet_listbox.insert(tk.END, pet.name)
    
window = tk.Tk()
window.title("Pet Game")
window.geometry("500x500")

button = tk.Button(window, text="Create Pet", command=create_pet)
button.pack(pady=10)

def show_status():
    if selected_pet:
        label.config(text=selected_pet.get_status())

status_button = tk.Button(window, text="Show Status", command=show_status)
status_button.pack(pady=10)

status1_label = tk.Label(window, text="No pet was created")
status1_label.pack(pady=10)

feed_button = tk.Button(window, text="Feed", command=feed_pet)
feed_button.pack(pady=10)
play_button = tk.Button(window, text="Play", command=play_pet)
play_button.pack(pady=10)
rest_button = tk.Button(window, text="Rest", command=rest_pet)
rest_button.pack(pady=10)

status_label = tk.Label(window, text="")
status_label.pack(pady=10)
            
save_button = tk.Button(window, text="Save Pets", command=save_to_file)
save_button.pack(pady=10)            

load_button = tk.Button(window, text="Load Pets", command=load_from_file)
load_button.pack(pady=10)
            
window.mainloop()
