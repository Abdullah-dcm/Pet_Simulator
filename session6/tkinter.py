import tkinter as tk
from pet_model import Pet

# Create a pet instance to use the imported class
my_pet = Pet("Buddy", "Dog")

window = tk.Tk()
window.title("Pet Game")
window.geometry("500x300")

# Add a label to display pet information
pet_label = tk.Label(window, text=f"Pet: {my_pet.name} ({my_pet.species})")
pet_label.pack(pady=20)

status_label = tk.Label(window, text=my_pet.get_status())
status_label.pack(pady=10)

window.mainloop()