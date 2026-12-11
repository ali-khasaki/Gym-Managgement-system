import tkinter as tk

from gym import Gym
from gui import GymApp

if __name__ == "__main__":
    root = tk.Tk()
    GymApp(root, Gym())
    root.mainloop()
