import tkinter as tk

def update_count(event=None):
    text = entry.get()
    count = len(text)
    counter_label.config(text=f"Current characters: {count}")

# create window
root = tk.Tk()
root.title("Character Counter")
root.geometry("500x120")

# Entry box
entry_label = tk.Label(root, text="Type your text here:")
entry_label.pack(pady=(10,0))

entry = tk.Entry(root, width=60, font=("Arial", 14))
entry.pack(pady=10)
entry.bind("<KeyRelease>", update_count)  # updates every keypress

# Counter label
counter_label = tk.Label(root, text="Current characters: 0", font=("Arial", 12))
counter_label.pack()

root.mainloop()