import tkinter as tk
from controller.main_controller import GUIController

if __name__ == "__main__":
    root = tk.Tk()
    controller = GUIController(root)
    root.mainloop()