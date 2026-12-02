from collections.abc import Callable
import tkinter as tk
from typing import Any, Callable, Literal
from constants import MAX, MIN, FONT_MEDIUM, FONT_SMALL, FONT_TITLE, FONT_MAIN_MENU

class Juste_Prix_GUI:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.geometry("600x700")
        self.root.title("Le Juste Prix")
        self.root.update_idletasks()

        self.main = Mainview(self.root)
        self.main.pack(fill="both", expand=True)

        self.root.wm_minsize(width=600, height=700)
        self.root.wm_maxsize(width=600, height=700)

class Mainview (tk.Frame):
    def __init__(self, *args, **kwargs):
        tk.Frame.__init__(self, *args, **kwargs)
        self.root = args[0]

        self.banner_text = tk.Label(text="Le Juste Prix", font=FONT_TITLE, foreground="yellow")
        self.banner_text.pack(padx=15, pady=15)

        self.game = GameWindow(border=15, relief="sunken")
        self.game.pack(fill="both", expand=True, padx=5, pady=5)

class GameWindow(tk.Frame):
    def __init__(self, *args, **kwargs):
        tk.Frame.__init__(self, *args, **kwargs)
        self.configure(background="gray")

        self.c_plus_c_moins = tk.StringVar()
        self.display = tk.Label(master= self, activebackground="black", fg="yellow", textvariable=self.c_plus_c_moins, font=FONT_MEDIUM)
        self.display.pack()
        self.c_plus_c_moins.set("C'est plus!")
        





app = Juste_Prix_GUI()
app.root.mainloop()
