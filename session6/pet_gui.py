import tkinter as tk
from pet_model import Pet
import os
import sys
from uttils import save_pets, load_pets

window = tk.Tk()
window.title("Pet Game")
window.geometry("500x300")

# Set display for remote/VPN connections
if 'DISPLAY' not in os.environ:
    os.environ['DISPLAY'] = ':0'

pet=None
selected_pet= none
    # Create a pet instance to use the imported class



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
pet_listbox.bind('<<ListboxSelect>>', select_pet)

def create_pet(name, species):
    global my_pet
    name = name_pet.get()
    species = species_pet.get()
    my_pet = Pet(name, species)
    my_pet.listbox.insert(tk.END, my_pet.name)
    pet_listbox.insert(tk.END, my_pet.name)
    name_pet.delete(0, tk.END)
    species_pet.delete(0, tk.END)
        
    label.config(text=f"Pet created: {my_pet.name} the {my_pet.species}")
status1_label.config(text=my_pet.get_status())
    

def update_status():
    status1_label.config(text=my_pet.get_status())


def select_pet(event):
    global pet
    seletion = pet_listbox.curselection()
    if selection:
        index = selection[0]
        pet = pet(index)
        status1_label.config(text=pet.get_status())
        status1_label.config(text=f"{pet.name} the [species] is created!"
        

def feed_pet():
    my_pet.feed()
    update_status()

def play_pet():
    my_pet.play()
    update_status()

def rest_pet():
    my_pet.rest()
    update_status()
                             

def save_to_file():
    save_pets("pets.txt", pets)
    status1_label.config(text="Pets saved to file")

def load_from_file():
    global selected_pet, pets
    my_pet.clear()
    my_pet_listbox.delete(0, tk.END)
    my_pet = None
    loaded = load_pets("pets.txt")
    pets.extend(loaded)     
    status1_label.config(text="Pets are loaded in listbox")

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


status_label = tk.Label(window, text="")
status_label.pack(pady=10)
            
save_button = tk.Button(window, text="Save Pets", command=save_to_file))
save_button.pack(pady=10)            

#load_button = tk.Button(window, text="Load Pets", command=load_to_file))
#load_button.pack(pady=10)
            
window.mainloop()




