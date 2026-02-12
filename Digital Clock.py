import tkinter as tk
from time import strftime

# Create window
root = tk.Tk()
root.title("Digital Clock")
root.geometry("400x150")
root.configure(bg="black")

# Function to update time
def update_time():
    current_time = strftime('%H:%M:%S')  # 24-hour format
    label.config(text=current_time)
    label.after(1000, update_time)  # Update every 1 second

# Create label
label = tk.Label(
    root,
    font=("Arial", 50, "bold"),
    background="black",
    foreground="cyan"
)

label.pack(anchor="center")

update_time()

root.mainloop()
