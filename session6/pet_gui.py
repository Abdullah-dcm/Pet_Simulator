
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


button = tk.Button(window, text="Create Pet", command=lambda: create_pet(name_pet.get(), species_pet.get()))
button.pack(pady=10)


window.mainloop()
