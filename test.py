import tkinter as tk
from constants import FONT_TITLE

root = tk.Tk()
lbl = tk.Label(root, text="Testing Size", font=FONT_TITLE, fg = "yellow")
lbl.pack()

# Prints the actual font Tkinter decided to use
print(lbl.cget("font")) 
root.mainloop()