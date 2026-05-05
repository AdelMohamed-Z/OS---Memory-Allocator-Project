import tkinter as tk
import sys
import os
from main_window import MainWindow


current_dir = os.path.dirname(os.path.abspath(__file__)) 
project_root = os.path.dirname(current_dir) 

if project_root not in sys.path:
    sys.path.insert(0, project_root)

def main():
    # 1. Creating the basic Tkinter window
    root = tk.Tk()
    
    # 2. Passing the main window class that will create the interface and connect it with the logic(core files)
    app = MainWindow(root)
    
    # 3. Running the program's loop
    print("Memory Allocation Simulator is running...")
    root.mainloop()

if __name__ == "__main__":
    main()

